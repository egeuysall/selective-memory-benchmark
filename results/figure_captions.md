# Week 7 Figure Captions

## Figure 1. Benchmark workflow

The benchmark transforms 90 project events into 30 evaluation questions, tests large-context prompting, TF-IDF RAG, and selective memory, then applies automated scoring followed by manual audit.

## Figure 2. Three-run automated accuracy

Automated accuracy across the saved replay and two fresh repetitions. Large context ranged from 76.7% to 86.7% and averaged 82.2% (SD 4.2 percentage points), traditional TF-IDF RAG ranged from 70.0% to 73.3% and averaged 71.1% (SD 1.6 percentage points), and selective memory ranged from 80.0% to 90.0% and averaged 84.4% (SD 4.2 percentage points). The repeated runs used the same model, dataset, prompts, and keyword rubric and were not manually audited.

## Figure 3. Audited error categories by approach

Counts of non-Correct audited answers by error category. Selective memory had one event-provenance error, one multi-owner-history error, and one irrelevant-information error, with no canceled-scope error; the category counts are mutually exclusive for this audit.

## Figure 4. RAG retrieval coverage

Top-five TF-IDF retrieval coverage across 30 questions. The retriever returned all supporting events for 23 questions, a partial set for 5, and no supporting event for 2. At least one supporting event was retrieved for 28/30 questions.

## Figure 5. Automated accuracy versus estimated token cost

Secondary efficiency figure. Accuracy is based on automated scoring before manual audit. Token cost is estimated using characters divided by four and does not represent exact billable cost. Each point includes one observed wall time from the saved replay. This figure should be interpreted separately from the publication-facing manually audited results.

Source: saved Week 6 result CSVs, two fresh repeat runs, Week 7 manual audit, and benchmark_run_metrics.json.
