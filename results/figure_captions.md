# Week 7 Figure Captions

## Figure 1. Benchmark workflow

The benchmark transforms 90 project events into 30 evaluation questions, tests large-context prompting, TF-IDF RAG, and selective memory, then applies automated scoring followed by manual audit.

## Figure 2. Audited accuracy across approaches

Publication-facing accuracy after manual review of the saved Week 6 replay. Large context achieved 26/30 (86.7%), traditional TF-IDF RAG achieved 24/30 (80.0%), and selective memory achieved 27/30 (90.0%).

## Figure 3. Audited error categories by approach

Counts of non-Correct audited answers by error category. Selective memory had one event-provenance error, one multi-owner-history error, and one irrelevant-information error, with no canceled-scope error; the category counts are mutually exclusive for this audit.

## Figure 4. RAG retrieval coverage

Top-five TF-IDF retrieval coverage across 30 questions. The retriever returned all supporting events for 23 questions, a partial set for 5, and no supporting event for 2. At least one supporting event was retrieved for 28/30 questions.

## Figure 5. Automated accuracy versus estimated token cost

Secondary efficiency figure. Accuracy is based on automated scoring before manual audit. Token cost is estimated using characters divided by four and does not represent exact billable cost. Each point includes one observed wall time from the saved replay. This figure should be interpreted separately from the publication-facing manually audited results.

Source: saved Week 6 result CSVs, Week 7 manual audit, and benchmark_run_metrics.json.
