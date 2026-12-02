# Independent benchmark repetitions

Recorded 2 isolated automated repetitions with engine `codex`, model `gpt-5.6-sol`, and top-k `5`.
The saved Week 6 replay and its Week 7 manual audit are unchanged.
These repetitions are a stability check, not replacement publication scores.

## Automated scores by run

| Run | Approach | Correct | Incomplete | Incorrect | Accuracy | Wall seconds |
|---|---|---:|---:|---:|---:|---:|
| run-1 | Large context | 26 | 3 | 1 | 86.7% | 28.014 |
| run-1 | Traditional TF-IDF RAG | 21 | 8 | 1 | 70.0% | 18.409 |
| run-1 | Selective memory | 27 | 2 | 1 | 90.0% | 23.698 |
| run-2 | Large context | 25 | 4 | 1 | 83.3% | 19.712 |
| run-2 | Traditional TF-IDF RAG | 22 | 7 | 1 | 73.3% | 33.474 |
| run-2 | Selective memory | 24 | 4 | 2 | 80.0% | 23.879 |

## Automated stability range

| Approach | Correct range | Accuracy range |
|---|---:|---:|
| Large context | 25 to 26 / 30 | 83.3% to 86.7% |
| Traditional TF-IDF RAG | 21 to 22 / 30 | 70.0% to 73.3% |
| Selective memory | 24 to 27 / 30 | 80.0% to 90.0% |

## RAG retrieval coverage

| Run | Full support | Partial support | No support | At least one supporting event |
|---|---:|---:|---:|---:|
| run-1 | 23 | 5 | 2 | 28 |
| run-2 | 23 | 5 | 2 | 28 |

## Interpretation

The saved audited result remains the only publication-facing result. These additional runs use automated keyword labels and should receive the same manual audit process before any pooled manuscript claim is made.

Raw responses are preserved under `results/repeat_runs_raw/`.
