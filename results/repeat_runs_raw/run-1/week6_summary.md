# RecallBench Results

The large-context baseline answered 26/30 questions
correctly. The TF-IDF RAG baseline answered 21/30 correctly
with the top five retrieved updates per question. Selective memory answered
27/30 correctly from the generated memory
table.

The top-five retrieval contained at least one supporting event for 28/30 questions and the full supporting event set for 23/30. RAG answer correctness is scored separately from retrieval coverage.

| Approach | Correct | Incomplete | Incorrect | Accuracy |
|---|---:|---:|---:|---:|
| Large context | 26 | 3 | 1 | 86.7% |
| TF-IDF RAG | 21 | 8 | 1 | 70.0% |
| Selective memory | 27 | 2 | 1 | 90.0% |

The comparison tests whether smaller retrieved contexts reduce conflict or
instead omit the newer event needed to replace an older fact. Automated labels
use a transparent keyword rubric and should be reviewed alongside the saved
answers before drawing conclusions.

The publication-facing Week 7 manual audit of this replay is recorded in
`results/week7_final_scoring.csv` and summarized in `results/week7_summary.md`.
It preserves these automated labels while adjudicating every non-Correct row.
