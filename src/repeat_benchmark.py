#!/usr/bin/env python3
"""Run isolated benchmark repetitions without replacing the saved replay."""

from __future__ import annotations

import argparse
import csv
import json
import shutil
import tempfile
from pathlib import Path

import benchmark

ROOT = benchmark.ROOT
RESULTS = ROOT / "results"
RAW_RESULTS = RESULTS / "repeat_runs_raw"


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def score(rows: list[dict[str, str]]) -> tuple[int, int, int]:
    return tuple(sum(row["Correct/Incorrect"] == label for row in rows) for label in ("Correct", "Incomplete", "Incorrect"))


def run_repeat(run_id: str, engine: str, model: str, top_k: int) -> list[dict[str, str]]:
    with tempfile.TemporaryDirectory(prefix=f"recallbench-{run_id}-") as temp_name:
        temp_root = Path(temp_name)
        temp_results = temp_root / "results"
        temp_memory = temp_root / "data" / "selective_memory.csv"
        temp_metrics = temp_results / "benchmark_run_metrics.json"
        original_results = benchmark.RESULTS
        original_memory = benchmark.MEMORY_OUTPUT
        original_metrics = benchmark.RUN_METRICS
        original_visuals = benchmark.generate_visual_benchmark
        benchmark.RESULTS = temp_results
        benchmark.MEMORY_OUTPUT = temp_memory
        benchmark.RUN_METRICS = temp_metrics
        benchmark.generate_visual_benchmark = lambda: None
        try:
            benchmark.run("all", engine, top_k, model)
            saved_raw = RAW_RESULTS / run_id
            saved_raw.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(temp_results, saved_raw, dirs_exist_ok=True)
            metrics = json.loads(temp_metrics.read_text(encoding="utf-8"))
            outputs = {
                "Large context": read_rows(temp_results / "week6_large_context_results.csv"),
                "Traditional TF-IDF RAG": read_rows(temp_results / "week6_rag_results.csv"),
                "Selective memory": read_rows(temp_results / "week6_selective_memory_results.csv"),
            }
        finally:
            benchmark.RESULTS = original_results
            benchmark.MEMORY_OUTPUT = original_memory
            benchmark.RUN_METRICS = original_metrics
            benchmark.generate_visual_benchmark = original_visuals

    records = []
    for approach, rows in outputs.items():
        correct, incomplete, incorrect = score(rows)
        record = {
            "Run": run_id,
            "Approach": approach,
            "Correct": str(correct),
            "Incomplete": str(incomplete),
            "Incorrect": str(incorrect),
            "Accuracy": f"{correct / len(rows):.4f}",
            "Wall seconds": f"{metrics['conditions'][{'Large context': 'large', 'Traditional TF-IDF RAG': 'rag', 'Selective memory': 'selective'}[approach]]['wall_seconds']:.3f}",
            "RAG full support": "",
            "RAG partial support": "",
            "RAG no support": "",
            "RAG at least one": "",
            "Engine": engine,
            "Model": model,
            "Top K": str(top_k),
        }
        if approach == "Traditional TF-IDF RAG":
            record.update({
                "RAG full support": str(sum(row["Supporting Event Coverage"] == "All" for row in rows)),
                "RAG partial support": str(sum(row["Supporting Event Coverage"] == "Partial" for row in rows)),
                "RAG no support": str(sum(row["Supporting Event Coverage"] == "None" for row in rows)),
                "RAG at least one": str(sum(row["Supporting Event Retrieved"] == "Yes" for row in rows)),
            })
        records.append(record)
    return records


def write_summary(records: list[dict[str, str]], runs: int, engine: str, model: str, top_k: int) -> None:
    fields = list(records[0])
    with (RESULTS / "repeat_runs.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)

    approach_order = ("Large context", "Traditional TF-IDF RAG", "Selective memory")
    by_approach = {approach: [row for row in records if row["Approach"] == approach] for approach in approach_order}
    lines = [
        "# Independent benchmark repetitions",
        "",
        f"Recorded {runs} isolated automated repetitions with engine `{engine}`, model `{model}`, and top-k `{top_k}`.",
        "The saved Week 6 replay and its Week 7 manual audit are unchanged.",
        "These repetitions are a stability check, not replacement publication scores.",
        "",
        "## Automated scores by run",
        "",
        "| Run | Approach | Correct | Incomplete | Incorrect | Accuracy | Wall seconds |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    for row in records:
        lines.append(
            f"| {row['Run']} | {row['Approach']} | {row['Correct']} | {row['Incomplete']} | {row['Incorrect']} | {float(row['Accuracy']):.1%} | {row['Wall seconds']} |"
        )
    lines += ["", "## Automated stability range", "", "| Approach | Correct range | Accuracy range |", "|---|---:|---:|"]
    for approach, rows in by_approach.items():
        correct_values = [int(row["Correct"]) for row in rows]
        accuracy_values = [float(row["Accuracy"]) for row in rows]
        lines.append(
            f"| {approach} | {min(correct_values)} to {max(correct_values)} / 30 | {min(accuracy_values):.1%} to {max(accuracy_values):.1%} |"
        )
    rag_rows = by_approach["Traditional TF-IDF RAG"]
    lines += [
        "",
        "## RAG retrieval coverage",
        "",
        "| Run | Full support | Partial support | No support | At least one supporting event |",
        "|---|---:|---:|---:|---:|",
    ]
    for row in rag_rows:
        lines.append(
            f"| {row['Run']} | {row['RAG full support']} | {row['RAG partial support']} | {row['RAG no support']} | {row['RAG at least one']} |"
        )
    lines += [
        "",
        "## Interpretation",
        "",
        "The saved audited result remains the only publication-facing result. These additional runs use automated keyword labels and should receive the same manual audit process before any pooled manuscript claim is made.",
        "",
        "Raw responses are preserved under `results/repeat_runs_raw/`.",
    ]
    (RESULTS / "repeat_run_summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--runs", type=int, choices=range(1, 6), default=2)
    parser.add_argument("--engine", choices=("codex", "oracle"), default="codex")
    parser.add_argument("--model", default="gpt-5.6-sol")
    parser.add_argument("--top-k", type=int, choices=range(3, 6), default=5)
    args = parser.parse_args()
    records = []
    for number in range(1, args.runs + 1):
        run_id = f"run-{number}"
        print(f"Running {run_id} with {args.engine}...")
        records.extend(run_repeat(run_id, args.engine, args.model, args.top_k))
    write_summary(records, args.runs, args.engine, args.model, args.top_k)
    print(f"Wrote {RESULTS / 'repeat_runs.csv'} and {RESULTS / 'repeat_run_summary.md'}")


if __name__ == "__main__":
    main()
