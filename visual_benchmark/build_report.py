#!/usr/bin/env python3
"""Generate publication-ready Week 7 figures and manuscript tables."""

from __future__ import annotations

import argparse
import csv
import hashlib
import html
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
RESULTS = ROOT / "results"
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
import benchmark  # noqa: E402

CONDITIONS = (
    ("Large context", "large", "week6_large_context_results.csv", "AI Answer", "week6_large_raw.json", "circle"),
    ("Traditional TF-IDF RAG", "rag", "week6_rag_results.csv", "RAG Answer", "week6_rag_raw.json", "square"),
    ("Selective memory", "selective", "week6_selective_memory_results.csv", "Selective-Memory Answer", "week6_selective_raw.json", "triangle"),
)
ERROR_CATEGORIES = (
    "Canceled/obsolete scope",
    "Event provenance",
    "Irrelevant-information overinclusion",
    "Missed QA rule detail",
    "Missed blocker transition",
    "Missed recovery requirement detail",
    "Multi-owner history",
)
EXAMPLE_QUESTION_IDS = ("Q03", "Q16", "Q17", "Q25", "Q27")
RUN_METRICS = RESULTS / "benchmark_run_metrics.json"
AUDITED_RESULTS = RESULTS / "week7_final_scoring.csv"
REPEAT_RESULTS = RESULTS / "repeat_runs.csv"
AUDIT_SOURCE = RESULTS / "week7_audit_source.json"
AUDIT_INPUTS = (
    RESULTS / "week6_large_context_results.csv",
    RESULTS / "week6_rag_results.csv",
    RESULTS / "week6_selective_memory_results.csv",
    RESULTS / "week6_large_raw.json",
    RESULTS / "week6_rag_raw.json",
    RESULTS / "week6_selective_raw.json",
)


class AuditStaleError(RuntimeError):
    """Raised when publication artifacts do not match the audited replay."""


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def ceil_tokens(characters: int) -> int:
    return math.ceil(characters / 4)


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def md(value: object) -> str:
    return str(value).replace("|", "\\|").replace("\n", "<br>")


def load_metrics() -> dict:
    if not RUN_METRICS.exists():
        return {"engine": "unknown", "top_k": 5, "mode": "unknown", "conditions": {}}
    return json.loads(RUN_METRICS.read_text(encoding="utf-8"))


def pct(correct: int, total: int) -> str:
    return f"{correct / total * 100:.1f}%"


def load_repeat_validation() -> dict:
    saved_accuracy = {}
    for name, _, result_name, *_ in CONDITIONS:
        rows = read_csv(RESULTS / result_name)
        saved_accuracy[name] = sum(row["Correct/Incorrect"] == "Correct" for row in rows) / len(rows)

    repeat_rows = read_csv(REPEAT_RESULTS)
    runs = sorted({row["Run"] for row in repeat_rows}, key=lambda value: int(value.split("-")[-1]))
    models = {row["Model"] for row in repeat_rows}
    if len(models) != 1 or len(runs) != 2:
        raise ValueError("repeat_runs.csv must contain two runs from one model")

    methods = []
    for name, key, *_ in CONDITIONS:
        values = [saved_accuracy[name]]
        for run in runs:
            rows = [row for row in repeat_rows if row["Run"] == run and row["Approach"] == name]
            if len(rows) != 1:
                raise ValueError(f"expected one {name} row for {run}")
            row = rows[0]
            total = sum(int(row[field]) for field in ("Correct", "Incomplete", "Incorrect"))
            values.append(int(row["Correct"]) / total)
        mean = sum(values) / len(values)
        standard_deviation = math.sqrt(sum((value - mean) ** 2 for value in values) / len(values))
        methods.append({
            "name": name,
            "key": key,
            "run_accuracies": values,
            "best_accuracy": max(values),
            "mean_accuracy": mean,
            "worst_accuracy": min(values),
            "sd_percentage_points": standard_deviation * 100,
        })
    return {
        "run_labels": ["Saved replay", *[run.replace("run-", "Repeat ") for run in runs]],
        "model": next(iter(models)),
        "methods": methods,
    }


def time_text(seconds: float | None) -> str:
    return f"{seconds:.3f}s" if seconds is not None else "time n/a"


def audit_input_hashes() -> dict[str, str]:
    return {
        str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in AUDIT_INPUTS
    }


def validate_audit_source() -> None:
    if not AUDIT_SOURCE.exists():
        raise AuditStaleError("missing results/week7_audit_source.json; run python3 src/week7_audit.py first")
    saved = json.loads(AUDIT_SOURCE.read_text(encoding="utf-8"))
    current = audit_input_hashes()
    if saved.get("files") != current:
        raise AuditStaleError(
            "automated replay changed after the last manual audit; run python3 src/week7_audit.py before generating publication figures"
        )


def text(x: float, y: float, value: str, class_name: str, anchor: str = "start") -> str:
    return f'<text class="{class_name}" x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}">{esc(value)}</text>'


def marker(method: dict, x: float, y: float) -> str:
    shape = method["shape"]
    if shape == "square":
        return f'<rect class="mark open" x="{x - 7:.1f}" y="{y - 7:.1f}" width="14" height="14" />'
    if shape == "triangle":
        return f'<path class="mark filled" d="M {x:.1f} {y - 9:.1f} L {x + 9:.1f} {y + 8:.1f} L {x - 9:.1f} {y + 8:.1f} Z" />'
    return f'<circle class="mark filled" cx="{x:.1f}" cy="{y:.1f}" r="7" />'


def svg_document(title: str, description: str, width: int, height: int, body: str, defs: str = "") -> str:
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="chart-title chart-description">
<title id="chart-title">{esc(title)}</title>
<desc id="chart-description">{esc(description)}</desc>
<style>
  text {{ font-family: Geist, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; fill: #111; }}
  .mono {{ font-family: Geist Mono, ui-monospace, SFMono-Regular, Menlo, monospace; }}
  .eyebrow {{ font-size: 12px; letter-spacing: 1.4px; fill: #666; }}
  .title {{ font-size: 34px; font-weight: 600; letter-spacing: -1.4px; }}
  .subtitle {{ font-size: 14px; fill: #666; }}
  .axis-title {{ font-size: 12px; fill: #666; }}
  .tick {{ font-size: 12px; fill: #666; }}
  .label {{ font-size: 14px; font-weight: 600; }}
  .detail {{ font-size: 12px; fill: #666; }}
  .note {{ font-size: 12px; fill: #666; }}
  .grid {{ stroke: #eaeaea; stroke-width: 1; }}
  .axis {{ stroke: #111; stroke-width: 1.2; }}
  .leader {{ stroke: #999; stroke-width: 1; fill: none; }}
  .mark {{ stroke: #111; stroke-width: 2; }}
  .mark.filled {{ fill: #111; }}
  .mark.open {{ fill: #fff; }}
  .hairline {{ stroke: #111; stroke-width: 1; }}
  .bar.dark {{ fill: #111; }}
  .bar.mid {{ fill: #777; }}
  .bar.open {{ fill: #fff; stroke: #111; stroke-width: 2; }}
  .box {{ fill: #fff; stroke: #111; stroke-width: 1.2; }}
  .arrow {{ stroke: #777; stroke-width: 1.5; fill: none; }}
</style>
{defs}
<rect width="{width}" height="{height}" fill="#fff" />
{body}
</svg>'''
    assert "\u2014" not in svg
    return svg


def load_snapshot() -> dict:
    validate_audit_source()
    events = benchmark.read_csv(DATA / "project_updates.csv")
    questions = benchmark.read_csv(DATA / "evaluation_questions.csv")
    current_state = benchmark.read_csv(DATA / "day30_current_state.csv")
    memory = benchmark.build_selective_memory(events, current_state)
    metrics = load_metrics()
    top_k = metrics.get("top_k", 5)
    contexts = {
        row["Question ID"]: benchmark.retrieve(row["Question"], events, top_k)
        for row in questions
    }
    prompts = {
        "large": benchmark.large_context_prompt(events, questions),
        "rag": benchmark.rag_prompt(questions, contexts),
        "selective": benchmark.selective_memory_prompt(questions, memory),
    }
    automated = []
    for name, key, result_name, _, raw_name, shape in CONDITIONS:
        rows = read_csv(RESULTS / result_name)
        raw = json.loads((RESULTS / raw_name).read_text(encoding="utf-8"))
        answer_chars = sum(len(answer["answer"]) for answer in raw["answers"])
        prompt_chars = len(prompts[key])
        timing = metrics.get("conditions", {}).get(key, {})
        automated.append({
            "name": name,
            "key": key,
            "shape": shape,
            "questions": len(rows),
            "correct": sum(row["Correct/Incorrect"] == "Correct" for row in rows),
            "incomplete": sum(row["Correct/Incorrect"] == "Incomplete" for row in rows),
            "incorrect": sum(row["Correct/Incorrect"] == "Incorrect" for row in rows),
            "prompt_chars": prompt_chars,
            "input_token_proxy": ceil_tokens(prompt_chars),
            "answer_chars": answer_chars,
            "output_token_proxy": ceil_tokens(answer_chars),
            "total_token_proxy": ceil_tokens(prompt_chars) + ceil_tokens(answer_chars),
            "wall_seconds": timing.get("wall_seconds"),
            "timing_source": timing.get("source", "saved run metrics"),
        })

    audited_rows = read_csv(AUDITED_RESULTS)
    audited = []
    for name, key, *_ in CONDITIONS:
        rows = [row for row in audited_rows if row["Approach"] == name]
        audited.append({
            "name": name,
            "key": key,
            "questions": len(rows),
            "correct": sum(row["Manual Label"] == "Correct" for row in rows),
            "partially_correct": sum(row["Manual Label"] == "Partially correct" for row in rows),
            "incorrect": sum(row["Manual Label"] == "Incorrect" for row in rows),
            "accuracy": sum(row["Manual Label"] == "Correct" for row in rows) / len(rows),
            "error_counts": {
                category: sum(
                    row["Manual Label"] != "Correct" and row["Manual Error Type"] == category
                    for row in rows
                )
                for category in ERROR_CATEGORIES
            },
        })

    rag_rows = read_csv(RESULTS / "week6_rag_results.csv")
    coverage = {
        "all": sum(row["Supporting Event Coverage"] == "All" for row in rag_rows),
        "partial": sum(row["Supporting Event Coverage"] == "Partial" for row in rag_rows),
        "none": sum(row["Supporting Event Coverage"] == "None" for row in rag_rows),
        "any": sum(row["Supporting Event Retrieved"] == "Yes" for row in rag_rows),
    }
    question_by_id = {row["Question ID"]: row for row in questions}
    examples = [
        {
            "id": question_id,
            "category": question_by_id[question_id]["Category"],
            "question": question_by_id[question_id]["Question"],
            "answer": question_by_id[question_id]["Correct Answer"],
            "support": question_by_id[question_id]["Supporting Current Event"],
        }
        for question_id in EXAMPLE_QUESTION_IDS
    ]
    failure_cases = [
        {
            "id": row["Question ID"],
            "method": row["Approach"],
            "label": row["Manual Label"],
            "expected": row["Expected Answer"],
            "answer": row["Answer"],
            "error": row["Manual Error Type"],
            "reason": row["Review Reason"],
        }
        for row in audited_rows
        if row["Manual Label"] != "Correct"
    ]
    snapshot = {
        "title": "Three-run automated accuracy",
        "source": "Automated scoring across the saved replay and two fresh repetitions",
        "run": {
            "engine": metrics.get("engine", "unknown"),
            "mode": metrics.get("mode", "unknown"),
            "top_k": metrics.get("top_k", 5),
            "recorded_at": metrics.get("recorded_at"),
            "events": len(events),
            "questions": len(questions),
        },
        "methods": automated,
        "repeat_validation": load_repeat_validation(),
        "audited_methods": audited,
        "error_categories": {
            category: {method["key"]: method["error_counts"][category] for method in audited}
            for category in ERROR_CATEGORIES
        },
        "rag_coverage": coverage,
        "example_questions": examples,
        "failure_cases": failure_cases,
        "notes": [
            "Audited accuracy counts only Manual Label = Correct out of 30.",
            "Three-run accuracy uses the saved replay plus two fresh automated repetitions.",
            "Repeated runs use the same model, dataset, prompts, and keyword rubric; they were not manually audited.",
            "The efficiency figure uses automated accuracy and an estimated token proxy, not USD.",
            "Manual review can correct wording-level false negatives but adds reviewer subjectivity.",
            "RAG retrieval coverage and answer correctness are separate measures.",
        ],
    }
    validate_snapshot(snapshot)
    return snapshot


def validate_snapshot(snapshot: dict) -> None:
    assert snapshot["run"]["events"] == 90
    assert snapshot["run"]["questions"] == 30
    assert len(snapshot["methods"]) == 3
    repeat_validation = snapshot["repeat_validation"]
    assert repeat_validation["run_labels"] == ["Saved replay", "Repeat 1", "Repeat 2"]
    assert len(repeat_validation["methods"]) == 3
    assert all(len(method["run_accuracies"]) == 3 for method in repeat_validation["methods"])
    assert len(snapshot["audited_methods"]) == 3
    assert [method["correct"] for method in snapshot["audited_methods"]] == [26, 24, 27]
    assert snapshot["rag_coverage"] == {"all": 23, "partial": 5, "none": 2, "any": 28}
    assert len(snapshot["example_questions"]) == 5
    assert len(snapshot["failure_cases"]) == 13
    assert all(method["questions"] == 30 for method in snapshot["methods"])
    assert all(method["total_token_proxy"] > 0 for method in snapshot["methods"])


def render_repeat_accuracy(snapshot: dict) -> str:
    width, height = 1200, 720
    left, right, top, bottom = 116, 76, 202, 520
    plot_h = bottom - top
    methods = snapshot["repeat_validation"]["methods"]
    positions = [280, 620, 960]
    body = "".join([
        text(84, 60, "RECALLBENCH", "eyebrow"),
        text(84, 104, "Three-run automated accuracy", "title"),
        text(84, 130, "Best / average / worst across 3 isolated runs / 30 questions per approach", "subtitle"),
        f'<line class="hairline" x1="{left}" y1="152" x2="{width - right}" y2="152" />',
    ])
    legend = (("dark", "Best"), ("mid", "Average"), ("open", "Worst"))
    for index, (bar_class, label) in enumerate(legend):
        x = 760 + index * 112
        body += f'<rect class="bar {bar_class}" x="{x}" y="166" width="18" height="12" />'
        body += text(x + 28, 177, label, "detail")
    for tick in (0, 25, 50, 75, 100):
        y = bottom - plot_h * tick / 100
        body += f'<line class="grid" x1="{left}" y1="{y:.1f}" x2="{width - right}" y2="{y:.1f}" />'
        body += text(left - 16, y + 4, f"{tick}%", "tick mono", "end")
    body += f'<line class="axis" x1="{left}" y1="{top}" x2="{left}" y2="{bottom}" />'
    body += f'<line class="axis" x1="{left}" y1="{bottom}" x2="{width - right}" y2="{bottom}" />'
    body += text(left, top - 14, "Accuracy", "axis-title")
    for index, method in enumerate(methods):
        x = positions[index]
        values = (method["best_accuracy"], method["mean_accuracy"], method["worst_accuracy"])
        for bar_index, value in enumerate(values):
            bar_x = x + (-56, 0, 56)[bar_index]
            y = bottom - plot_h * value
            bar_class = ("dark", "mid", "open")[bar_index]
            body += f'<rect class="bar {bar_class}" x="{bar_x - 22}" y="{y:.1f}" width="44" height="{bottom - y:.1f}" />'
            body += text(bar_x, y - 12, f"{value * 100:.1f}%", "detail mono", "middle")
        body += text(x, bottom + 30, method["name"].replace("Traditional TF-IDF ", "TF-IDF "), "label", "middle")
        body += text(x, bottom + 51, f"average {method['mean_accuracy'] * 100:.1f}% / SD {method['sd_percentage_points']:.1f} pp", "detail mono", "middle")
    body += text(width - right, 632, "Automated keyword scoring / saved replay + 2 fresh repeats / 30 questions each.", "note", "end")
    body += text(width - right, 654, "Best, average, and worst show run-to-run accuracy; repeats were not manually audited.", "note mono", "end")
    return svg_document(
        snapshot["title"],
        "Grouped bar chart of best, average, and worst automated accuracy across the saved replay and two fresh repetitions for large context, TF-IDF RAG, and selective memory.",
        width,
        height,
        body,
    )


def render_efficiency_tradeoff(snapshot: dict) -> str:
    width, height = 1200, 800
    left, right, top, bottom = 116, 76, 188, 540
    plot_w, plot_h = width - left - right, bottom - top
    methods = snapshot["methods"]
    max_cost = max(method["total_token_proxy"] for method in methods)
    x_max = max_cost * 1.18

    def x_position(cost: int) -> float:
        return left + plot_w * cost / x_max

    def y_position(accuracy: float) -> float:
        return bottom - plot_h * accuracy

    body = "".join([
        text(84, 60, "RECALLBENCH", "eyebrow"),
        text(84, 104, "Automated accuracy versus estimated token cost", "title"),
        text(84, 130, f"Secondary efficiency view / automated accuracy only / 90 events / 30 questions / {snapshot['run']['engine']} / top-k {snapshot['run']['top_k']}", "subtitle"),
        f'<line class="hairline" x1="{left}" y1="152" x2="{width - right}" y2="152" />',
    ])
    for tick in (0.0, 0.25, 0.5, 0.75, 1.0):
        y = y_position(tick)
        body += f'<line class="grid" x1="{left}" y1="{y:.1f}" x2="{left + plot_w}" y2="{y:.1f}" />'
        body += text(left - 16, y + 4, f"{tick * 100:.0f}%", "tick mono", "end")
    for tick in (0, 5000, 10000, 15000):
        if tick > x_max:
            continue
        x = x_position(tick)
        body += f'<line class="grid" x1="{x:.1f}" y1="{top}" x2="{x:.1f}" y2="{bottom}" />'
        body += text(x, bottom + 24, f"{tick // 1000}k" if tick else "0", "tick mono", "middle")
    body += f'<line class="axis" x1="{left}" y1="{top}" x2="{left}" y2="{bottom}" />'
    body += f'<line class="axis" x1="{left}" y1="{bottom}" x2="{left + plot_w}" y2="{bottom}" />'
    body += text(left, top - 12, "Automated accuracy only", "axis-title")
    body += text(left + plot_w / 2, bottom + 50, "Estimated total token-cost proxy, lower is cheaper", "axis-title", "middle")
    label_positions = {"large": (-24, -64, "end"), "rag": (-24, 60, "end"), "selective": (28, -70, "start")}
    for method in methods:
        accuracy = method["correct"] / method["questions"]
        x = x_position(method["total_token_proxy"])
        y = y_position(accuracy)
        dx, dy, anchor = label_positions[method["key"]]
        label_x, label_y = x + dx, y + dy
        line_end_x = label_x + (7 if anchor == "start" else -7)
        line_end_y = label_y + (4 if dy < 0 else -20)
        body += f'<path class="leader" d="M {x:.1f} {y:.1f} L {line_end_x:.1f} {line_end_y:.1f}" />'
        body += marker(method, x, y)
        body += text(label_x, label_y, method["name"], "label", anchor)
        body += text(label_x, label_y + 20, f"{method['correct']}/30 / {pct(method['correct'], method['questions'])} / {method['total_token_proxy']:,} tokens", "detail mono", anchor)
        body += text(label_x, label_y + 39, time_text(method["wall_seconds"]), "detail mono", anchor)
    legend_x, legend_y = left + plot_w - 410, 130
    for index, method in enumerate(methods):
        x = legend_x + index * 142
        body += marker(method, x, legend_y - 4)
        body += text(x + 16, legend_y, method["name"].replace("Traditional TF-IDF ", "TF-IDF "), "detail")
    rag = next(method for method in methods if method["key"] == "rag")
    selective = next(method for method in methods if method["key"] == "selective")
    token_delta = (selective["total_token_proxy"] / rag["total_token_proxy"] - 1) * 100
    selective_time, rag_time = selective["wall_seconds"], rag["wall_seconds"]
    time_delta = ((selective_time / rag_time) - 1) * 100 if selective_time is not None and rag_time else None
    time_note = f"{time_delta:.1f}% slower than RAG" if time_delta is not None else "time unavailable"
    body += '<line class="hairline" x1="116" y1="620" x2="1124" y2="620" />'
    body += text(116, 650, "Metric-specific readout", "eyebrow")
    body += text(116, 676, f"Selective memory: {pct(selective['correct'], selective['questions'])} automated accuracy / {abs(token_delta):.1f}% lower token proxy than RAG / {time_note}", "note mono")
    body += text(116, 700, "RAG is fastest. Exact USD is unavailable from this replay. Use the audited accuracy figure for the main result.", "note")
    body += text(1124, 744, "Accuracy = automated Correct / 30. Cost = ceil(characters / 4). Time = one observed run.", "note mono", "end")
    body += text(1124, 768, "Source: current results/week6_* CSVs and benchmark_run_metrics.json", "note mono", "end")
    return svg_document(
        "Automated accuracy versus estimated token cost",
        "Secondary efficiency figure. Accuracy is automated Correct divided by 30. The x-axis is an estimated total token proxy, not billable USD, and labels include one observed wall time per condition.",
        width,
        height,
        body,
    )


def render_error_categories(snapshot: dict) -> str:
    width, height = 1400, 850
    left, right, top = 420, 110, 190
    row_height, bar_height, x_max = 78, 14, 2
    plot_w = width - left - right
    methods = snapshot["audited_methods"]
    body = "".join([
        text(84, 60, "RECALLBENCH", "eyebrow"),
        text(84, 104, "Audited error categories by approach", "title"),
        text(84, 130, "Counts of non-Correct audited answers / 30 questions / categories are mutually exclusive", "subtitle"),
        f'<line class="hairline" x1="{left}" y1="152" x2="{width - right}" y2="152" />',
    ])
    for tick in (0, 1, 2):
        x = left + plot_w * tick / x_max
        body += f'<line class="grid" x1="{x:.1f}" y1="{top - 20}" x2="{x:.1f}" y2="{top + row_height * len(ERROR_CATEGORIES) - 20}" />'
        body += text(x, top + row_height * len(ERROR_CATEGORIES) + 16, str(tick), "tick mono", "middle")
    for index, category in enumerate(ERROR_CATEGORIES):
        center = top + index * row_height
        body += text(left - 18, center + 5, category, "detail", "end")
        for method_index, method in enumerate(methods):
            value = snapshot["error_categories"][category][method["key"]]
            y = center - 25 + method_index * 22
            bar_class = ("dark", "mid", "open")[method_index]
            bar_width = plot_w * value / x_max
            body += f'<rect class="bar {bar_class}" x="{left}" y="{y}" width="{bar_width:.1f}" height="{bar_height}" />'
            body += text(left + bar_width + 8, y + 11, str(value), "detail mono")
    legend_y = 790
    legend_x = left
    for index, method in enumerate(methods):
        x = legend_x + index * 220
        bar_class = ("dark", "mid", "open")[index]
        body += f'<rect class="bar {bar_class}" x="{x}" y="{legend_y - 11}" width="18" height="12" />'
        body += text(x + 28, legend_y, method["name"].replace("Traditional TF-IDF ", "TF-IDF "), "detail")
    body += text(width - right, 820, "Manual audit categories come from the saved Week 7 scoring table. Zero means no audited non-Correct answer in that category.", "note", "end")
    return svg_document(
        "Audited error categories by approach",
        "Grouped horizontal bars compare audited error categories across large context, TF-IDF RAG, and selective memory. Counts are non-Correct answers out of 30.",
        width,
        height,
        body,
    )


def render_rag_coverage(snapshot: dict) -> str:
    width, height = 1200, 700
    left, right, top, bottom = 116, 76, 180, 500
    plot_h = bottom - top
    coverage = snapshot["rag_coverage"]
    categories = (("Full support", coverage["all"]), ("Partial support", coverage["partial"]), ("No support", coverage["none"]))
    positions = [280, 620, 960]
    body = "".join([
        text(84, 60, "RECALLBENCH", "eyebrow"),
        text(84, 104, "RAG retrieval coverage", "title"),
        text(84, 130, "Top-five TF-IDF retrieval / 30 questions / retrieval quality is separate from answer correctness", "subtitle"),
        f'<line class="hairline" x1="{left}" y1="152" x2="{width - right}" y2="152" />',
    ])
    for tick in (0, 10, 20, 30):
        y = bottom - plot_h * tick / 30
        body += f'<line class="grid" x1="{left}" y1="{y:.1f}" x2="{width - right}" y2="{y:.1f}" />'
        body += text(left - 16, y + 4, str(tick), "tick mono", "end")
    body += f'<line class="axis" x1="{left}" y1="{top}" x2="{left}" y2="{bottom}" />'
    body += f'<line class="axis" x1="{left}" y1="{bottom}" x2="{width - right}" y2="{bottom}" />'
    body += text(left, top - 14, "Questions", "axis-title")
    for index, (label, value) in enumerate(categories):
        x = positions[index]
        y = bottom - plot_h * value / 30
        bar_class = ("dark", "mid", "open")[index]
        body += f'<rect class="bar {bar_class}" x="{x - 70}" y="{y:.1f}" width="140" height="{bottom - y:.1f}" />'
        body += text(x, y - 16, f"{value}/30 / {value / 30 * 100:.1f}%", "label mono", "middle")
        body += text(x, bottom + 30, label, "label", "middle")
    body += text(width - right, 610, f"At least one supporting event retrieved: {coverage['any']}/30 / {coverage['any'] / 30 * 100:.1f}%", "note mono", "end")
    body += text(width - right, 634, "Full, partial, and no-support categories are mutually exclusive; the at-least-one figure is a separate rollup.", "note", "end")
    return svg_document(
        "RAG retrieval coverage",
        "Bar chart of full, partial, and no supporting-event coverage in the top-five TF-IDF RAG context for 30 questions. At least one supporting event was retrieved for 28 questions.",
        width,
        height,
        body,
    )


def render_workflow(snapshot: dict) -> str:
    width, height = 1400, 700
    box_y, box_w, box_h, gap = 260, 190, 105, 38
    labels = [
        ("90 project events", "30-day timeline"),
        ("30 questions", "same rubric"),
        ("Three approaches", "large / RAG / selective"),
        ("Automated scoring", "keyword rubric"),
        ("Manual audit", "non-Correct rows"),
        ("Final comparison", "accuracy and errors"),
    ]
    start_x = 50
    defs = '<defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M 0 0 L 8 4 L 0 8 Z" fill="#777" /></marker></defs>'
    body = "".join([
        text(84, 60, "RECALLBENCH", "eyebrow"),
        text(84, 104, "Benchmark workflow", "title"),
        text(84, 130, "From project history to audited comparison / 90 events / 30 evaluation questions", "subtitle"),
        '<line class="hairline" x1="116" y1="152" x2="1284" y2="152" />',
    ])
    for index, (label, detail) in enumerate(labels):
        x = start_x + index * (box_w + gap)
        body += f'<rect class="box" x="{x}" y="{box_y}" width="{box_w}" height="{box_h}" rx="4" />'
        body += text(x + box_w / 2, box_y + 42, label, "label", "middle")
        body += text(x + box_w / 2, box_y + 70, detail, "detail", "middle")
        if index < len(labels) - 1:
            x1 = x + box_w + 8
            x2 = x + box_w + gap - 8
            body += f'<path class="arrow" marker-end="url(#arrow)" d="M {x1} {box_y + box_h / 2} L {x2} {box_y + box_h / 2}" />'
    body += text(700, 470, "The publication-facing score uses the manual audit; automated labels remain available for reproducibility.", "note", "middle")
    body += text(700, 500, "RAG retrieval coverage is reported separately from answer correctness.", "note mono", "middle")
    return svg_document(
        "Benchmark workflow",
        "Flow diagram showing 90 project events becoming 30 evaluation questions, three tested approaches, automated scoring, manual audit, and final comparison.",
        width,
        height,
        body,
        defs,
    )


def write_tables(snapshot: dict) -> None:
    table1 = [
        "# Table 1. Example benchmark questions",
        "",
        "Five representative questions from the 30-question benchmark.",
        "",
        "| Question ID | Question type | Question | Correct answer | Supporting event IDs |",
        "|---|---|---|---|---|",
    ]
    for row in snapshot["example_questions"]:
        table1.append(f"| {row['id']} | {md(row['category'])} | {md(row['question'])} | {md(row['answer'])} | {md(row['support'])} |")
    table1 += ["", "Source: `data/evaluation_questions.csv`.", ""]
    (RESULTS / "table1_example_questions.md").write_text("\n".join(table1), encoding="utf-8")

    table2 = [
        "# Table 2. Audited failure cases",
        "",
        f"All {len(snapshot['failure_cases'])} non-Correct rows in the saved Week 7 manual audit are included.",
        "",
        "| Question ID | Method | Audited label | Expected answer | Model answer | Error category | Why it failed |",
        "|---|---|---|---|---|---|---|",
    ]
    for row in snapshot["failure_cases"]:
        table2.append("| " + " | ".join(md(row[key]) for key in ("id", "method", "label", "expected", "answer", "error", "reason")) + " |")
    table2 += ["", "Source: `results/week7_final_scoring.csv`; selective-memory failure is Q23 event provenance.", ""]
    (RESULTS / "table2_failure_cases.md").write_text("\n".join(table2), encoding="utf-8")


def write_captions(snapshot: dict) -> None:
    captions = [
        "# Week 7 Figure Captions",
        "",
        "## Figure 1. Benchmark workflow",
        "",
        "The benchmark transforms 90 project events into 30 evaluation questions, tests large-context prompting, TF-IDF RAG, and selective memory, then applies automated scoring followed by manual audit.",
        "",
        "## Figure 2. Three-run automated accuracy",
        "",
        "Automated accuracy across the saved replay and two fresh repetitions. Large context ranged from 76.7% to 86.7% and averaged 82.2% (SD 4.2 percentage points), traditional TF-IDF RAG ranged from 70.0% to 73.3% and averaged 71.1% (SD 1.6 percentage points), and selective memory ranged from 80.0% to 90.0% and averaged 84.4% (SD 4.2 percentage points). The repeated runs used the same model, dataset, prompts, and keyword rubric and were not manually audited.",
        "",
        "## Figure 3. Audited error categories by approach",
        "",
        "Counts of non-Correct audited answers by error category. Selective memory had one event-provenance error, one multi-owner-history error, and one irrelevant-information error, with no canceled-scope error; the category counts are mutually exclusive for this audit.",
        "",
        "## Figure 4. RAG retrieval coverage",
        "",
        "Top-five TF-IDF retrieval coverage across 30 questions. The retriever returned all supporting events for 23 questions, a partial set for 5, and no supporting event for 2. At least one supporting event was retrieved for 28/30 questions.",
        "",
        "## Figure 5. Automated accuracy versus estimated token cost",
        "",
        "Secondary efficiency figure. Accuracy is based on automated scoring before manual audit. Token cost is estimated using characters divided by four and does not represent exact billable cost. Each point includes one observed wall time from the saved replay. This figure should be interpreted separately from the publication-facing manually audited results.",
        "",
        "Source: saved Week 6 result CSVs, two fresh repeat runs, Week 7 manual audit, and benchmark_run_metrics.json.",
        "",
    ]
    (RESULTS / "figure_captions.md").write_text("\n".join(captions), encoding="utf-8")


def build_artifacts(snapshot: dict) -> dict[str, str]:
    return {
        "benchmark.svg": render_repeat_accuracy(snapshot),
        "workflow.svg": render_workflow(snapshot),
        "error_categories.svg": render_error_categories(snapshot),
        "rag_retrieval_coverage.svg": render_rag_coverage(snapshot),
        "efficiency_tradeoff.svg": render_efficiency_tradeoff(snapshot),
    }


def validate_artifacts(artifacts: dict[str, str]) -> None:
    assert set(artifacts) == {
        "benchmark.svg",
        "workflow.svg",
        "error_categories.svg",
        "rag_retrieval_coverage.svg",
        "efficiency_tradeoff.svg",
    }
    for name, svg in artifacts.items():
        assert svg.startswith("<svg "), name
        assert svg.count("<title") == 1, name
        assert svg.count("<desc") == 1, name
        assert "<html" not in svg.lower(), name
        assert "\u2014" not in svg, name
    assert "Three-run automated accuracy" in artifacts["benchmark.svg"]
    assert "Automated accuracy only" in artifacts["efficiency_tradeoff.svg"]


def validate_on_disk(snapshot: dict, artifacts: dict[str, str]) -> None:
    snapshot_path = OUT / "benchmark_snapshot.json"
    assert snapshot_path.exists(), snapshot_path
    assert json.loads(snapshot_path.read_text(encoding="utf-8")) == snapshot
    for name, content in artifacts.items():
        path = OUT / name
        assert path.exists(), path
        assert path.read_text(encoding="utf-8").rstrip("\n") == content, name
    table1 = (RESULTS / "table1_example_questions.md").read_text(encoding="utf-8")
    table2 = (RESULTS / "table2_failure_cases.md").read_text(encoding="utf-8")
    captions = (RESULTS / "figure_captions.md").read_text(encoding="utf-8")
    assert "| Question ID | Question type | Question | Correct answer | Supporting event IDs |" in table1
    assert f"All {len(snapshot['failure_cases'])} non-Correct rows" in table2
    assert "Figure 2. Three-run automated accuracy" in captions


def write_artifacts() -> dict:
    snapshot = load_snapshot()
    artifacts = build_artifacts(snapshot)
    validate_artifacts(artifacts)
    (OUT / "benchmark_snapshot.json").write_text(json.dumps(snapshot, indent=2) + "\n", encoding="utf-8")
    for name, content in artifacts.items():
        (OUT / name).write_text(content + "\n", encoding="utf-8")
    write_tables(snapshot)
    write_captions(snapshot)
    return snapshot


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Validate publication figures and tables without writing them")
    args = parser.parse_args()
    snapshot = load_snapshot()
    artifacts = build_artifacts(snapshot)
    validate_artifacts(artifacts)
    if args.check:
        validate_on_disk(snapshot, artifacts)
        print("Validated five on-disk Week 7 SVG figures, snapshot, tables, and captions.")
        return
    (OUT / "benchmark_snapshot.json").write_text(json.dumps(snapshot, indent=2) + "\n", encoding="utf-8")
    for name, content in artifacts.items():
        (OUT / name).write_text(content + "\n", encoding="utf-8")
    write_tables(snapshot)
    write_captions(snapshot)
    print("Wrote five visual_benchmark SVGs, benchmark_snapshot.json, two manuscript tables, and figure captions.")


if __name__ == "__main__":
    main()
