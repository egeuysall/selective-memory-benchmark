# Independent benchmark repetitions

Recorded 2 isolated automated repetitions with engine `codex` and top-k `5`.
The saved Week 6 replay and its Week 7 manual audit are unchanged.
These repetitions are a stability check, not replacement publication scores.

## Automated scores by run

| Run | Approach | Correct | Incomplete | Incorrect | Accuracy | Wall seconds |
|---|---|---:|---:|---:|---:|---:|
| run-1 | Large context | 24 | 6 | 0 | 80.0% | 166.960 |
| run-1 | Traditional TF-IDF RAG | 22 | 7 | 1 | 73.3% | 141.827 |
| run-1 | Selective memory | 25 | 4 | 1 | 83.3% | 245.610 |
| run-2 | Large context | 22 | 8 | 0 | 73.3% | 216.349 |
| run-2 | Traditional TF-IDF RAG | 20 | 9 | 1 | 66.7% | 200.947 |
| run-2 | Selective memory | 22 | 7 | 1 | 73.3% | 211.230 |

## Automated stability range

| Approach | Correct range | Accuracy range |
|---|---:|---:|
| Large context | 22 to 24 / 30 | 73.3% to 80.0% |
| Traditional TF-IDF RAG | 20 to 22 / 30 | 66.7% to 73.3% |
| Selective memory | 22 to 25 / 30 | 73.3% to 83.3% |

## RAG retrieval coverage

| Run | Full support | Partial support | No support | At least one supporting event |
|---|---:|---:|---:|---:|
| run-1 | 23 | 5 | 2 | 28 |
| run-2 | 23 | 5 | 2 | 28 |

## Interpretation

The saved audited result remains the only publication-facing result. These additional runs use automated keyword labels and should receive the same manual audit process before any pooled manuscript claim is made.

Raw responses are preserved under `results/repeat_runs_raw/`.
