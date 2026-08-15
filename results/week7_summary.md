# Week 7 Scoring and Analysis

This is the publication-facing score for the saved Week 6 live replay.
The original automated keyword labels remain in the Week 6 CSVs; this
audited table records every automated non-Correct row plus three
automated-correct false positives found during independent review.
The headline score counts only `Correct` as correct and does not combine
accuracy, token cost, or time into a subjective composite.

## Final audited result

| Approach | Correct | Partially correct | Incorrect | Accuracy |
|---|---:|---:|---:|---:|
| Large context | 26 | 3 | 1 | 86.7% |
| Traditional TF-IDF RAG | 24 | 5 | 1 | 80.0% |
| Selective memory | 27 | 2 | 1 | 90.0% |

The reconciled final manuscript numbers are therefore **large context
26/30 (86.7%)**, **traditional TF-IDF RAG 24/30 (80.0%)**, and
**selective memory 27/30 (90.0%)**. The older 24/22/26 replay is
historical only; the automated labels for the current replay are retained
as 23/21/25 for auditability.

## Automated versus audited labels

| Approach | Automated correct | Audited correct | Promoted | Downgraded | Rows changed |
|---|---:|---:|---:|---:|---:|
| Large context | 23/30 | 26/30 | 4 | 1 | 5 |
| Traditional TF-IDF RAG | 21/30 | 24/30 | 3 | 0 | 3 |
| Selective memory | 25/30 | 27/30 | 4 | 2 | 6 |

The audit records both wording-level false negatives promoted after review
and keyword-rubric false positives downgraded for missing or overinclusive
content. These are labels applied to the saved answers, not changes to them.

## Where selective memory helped

Selective memory was the only approach with the highest audited label on:

- `Q16`
- `Q17`
- `Q25`

These are the examples to inspect in the Results and Discussion sections.

## Selective-memory failure

| Question | Audited label | Cause |
|---|---|---|
| `Q16` | Partially correct | Multi-owner history: It names legacy accessibility cleanup but substitutes terminal draft recovery and the static HTML QA gate for privacy-safe learning analytics. |
| `Q23` | Incorrect | Event provenance: The question asks for E081 and E086, but the answer cites E084, E085, E089, and E090 instead. |
| `Q29` | Partially correct | Irrelevant-information overinclusion: It names the draft demo checklist and expired sprint review, but adds unrelated temporary fixtures, a recovery experiment, and a duplicate analytics issue. |

The selective-memory miss is an event-provenance error: the answer
described nearby keyboard-coverage changes but did not cite the two
events requested by the question (E081 and E086).

## Audited error categories

| Error category | Large context | Traditional TF-IDF RAG | Selective memory |
|---|---:|---:|---:|
| Canceled/obsolete scope | 1 | 1 | 0 |
| Event provenance | 0 | 0 | 1 |
| Irrelevant-information overinclusion | 1 | 1 | 1 |
| Missed QA rule detail | 0 | 1 | 0 |
| Missed blocker transition | 1 | 1 | 0 |
| Missed recovery requirement detail | 0 | 1 | 0 |
| Multi-owner history | 1 | 1 | 1 |

## RAG retrieval coverage

The top-five RAG context retrieved at least one supporting current event
for 28/30 questions, all supporting events for 23/30, a partial set for
5/30, and none for 2/30. Retrieval coverage and answer correctness remain
separate measures.

## Short manuscript summary

Selective memory performed best with 27/30 correct answers (90.0%),
followed by large context at 26/30 (86.7%) and traditional TF-IDF RAG
at 24/30 (80.0%). RAG made the most non-Correct responses when partial
answers are counted, while selective memory made zero canceled-scope
errors, one event-provenance error, one multi-owner partial, and one
irrelevant-information partial. The result supports selective
memory as a promising way to preserve current facts and filter obsolete
information, but the single replay and manual audit limit generalization.

## Publication figures and tables

- [Figure 1: Benchmark workflow](../visual_benchmark/workflow.svg)
- [Figure 2: Audited accuracy](../visual_benchmark/benchmark.svg)
- [Figure 3: Audited error categories](../visual_benchmark/error_categories.svg)
- [Figure 4: RAG retrieval coverage](../visual_benchmark/rag_retrieval_coverage.svg)
- [Figure 5: Automated efficiency tradeoff](../visual_benchmark/efficiency_tradeoff.svg)
- [Table 1: Example benchmark questions](table1_example_questions.md)
- [Table 2: Audited failure cases](table2_failure_cases.md)
- [Figure captions](figure_captions.md)
- [Related-work notes](../RELATED_WORK_NOTES.md)

Figure 2 is the main manuscript result. Figure 5 is secondary and uses
automated accuracy only; its token-cost axis is an estimated proxy, not
billable USD.

## Audit limitation

The automated keyword rubric both undercounted some semantically complete
answers and allowed three overinclusive or incorrect false positives.
Manual review promoted 4 large-context rows, 3 RAG rows, and 4
selective-memory rows, while downgrading 1 large-context row and 2
selective-memory rows. This improves fairness but introduces reviewer
subjectivity. Independent human sign-off is still required before
manuscript submission.

## Reproduce

```bash
python3 src/week7_audit.py
python3 visual_benchmark/build_report.py --check
```

The audit script regenerates the scoring CSVs, this summary, five SVG
figures, two manuscript tables, and figure captions from the saved replay.
