# RecallBench publication preparation

This document prepares the Week 7 evidence for manuscript writing. It does
not start or update the Week 8 Asana task.

## Central claim to test

Selective memory produced the highest audited accuracy on this saved replay,
while traditional TF-IDF RAG was fastest. The result is a focused case study,
not evidence of universal superiority across models or datasets.

## Results section draft

On the saved 30-question replay, selective memory achieved 27/30 correct
answers (90.0%), compared with 26/30 (86.7%) for large-context prompting and
24/30 (80.0%) for traditional TF-IDF RAG. The publication-facing scores come
from manual adjudication of every automated non-Correct response plus three
automated-correct false positives identified during independent review. The
automated keyword rubric initially recorded 25/30, 23/30, and 21/30 correct
answers for selective memory, large context, and RAG, respectively. Manual
review promoted 4 selective-memory answers, 4 large-context answers, and 3
RAG answers, while downgrading 2 selective-memory answers and 1 large-context
answer. Selective memory was the only approach with the highest audited label
on Q16, Q17, and Q25.

RAG retrieved at least one supporting current event for 28/30 questions, the
full supporting event set for 23/30, a partial set for 5/30, and no supporting
event for 2/30. This separates retrieval coverage from answer correctness.
The saved automated timing replay recorded 108.809 seconds for RAG,
150.057 seconds for large context, and 217.326 seconds for selective memory.
The corresponding estimated total token proxies were 15,236, 9,085, and
12,484. These are separate efficiency measures and are not combined into a
composite score.

## Methods section outline

1. Construct a fictional 30-day software-project timeline containing 90
   timestamped events, including ownership changes, requirement updates,
   blockers, cancellations, and obsolete information.
2. Evaluate 30 questions that require current-state retrieval, temporal
   reasoning, conflict resolution, provenance, and filtering of irrelevant or
   canceled facts.
3. Run three conditions over the same questions:
   - large-context prompting with the full event history;
   - traditional TF-IDF RAG with the top five retrieved events per question;
   - selective memory using a structured memory table with current, updated,
     outdated, canceled, use, ignore, and supporting-event fields.
4. Apply the transparent automated keyword rubric to every response.
5. Manually adjudicate every automated non-Correct row as Correct, Partially
   correct, or Incorrect, while preserving the original answer, rubric label,
   supporting event IDs, and review reason.
6. Report audited accuracy, error categories, retrieval coverage, and timing
   or token-proxy measurements separately.

Primary files: `data/project_updates.csv`, `data/evaluation_questions.csv`,
`data/day30_current_state.csv`, `data/selective_memory.csv`, and
`results/week7_final_scoring.csv`.

## Discussion section draft

Selective memory performed best on the audited accuracy measure and avoided
canceled-scope, blocker-transition, and recovery-detail errors. It still had
partial weaknesses on Q16 and Q29, involving multi-owner history and
irrelevant-information overinclusion. Its only Incorrect result was Q23,
where the answer described the right topic but cited nearby events E084, E085,
E089, and E090 instead of the exact requested source events E081 and E086.
This shows that structured state selection can preserve current facts without
guaranteeing exact event provenance. RAG was fastest and
retrieved at least one relevant event for most questions, but retrieval
coverage did not guarantee a correct answer. The results therefore suggest
that selective memory is promising for changing project information, with
provenance control remaining an important limitation.

## Limitations section draft

This study has several limitations. The benchmark contains 90 fictional
events and 30 questions, and the current comparison is based on one saved
replay. The automated keyword rubric undercounted some semantically complete
answers, so manual adjudication was used for the publication-facing score;
that review introduces subjectivity and requires independent human sign-off.
The timing and token measurements come from one local replay, and the token
value is a character-based proxy rather than billable USD. The RAG condition
uses a simple TF-IDF retriever and top-five context, while selective memory is
an explicit rule-based table. Additional independent repetitions are recorded
separately and must be manually audited before pooled claims are made.

## Figures and tables

1. `visual_benchmark/workflow.svg`: study design and evaluation pipeline.
2. `visual_benchmark/benchmark.svg`: primary audited accuracy comparison.
3. `visual_benchmark/error_categories.svg`: audited error categories.
4. `visual_benchmark/rag_retrieval_coverage.svg`: RAG retrieval coverage.
5. `visual_benchmark/efficiency_tradeoff.svg`: secondary automated-only
   accuracy and token-proxy/time tradeoff.
6. `results/table1_example_questions.md`: representative benchmark items.
7. `results/table2_failure_cases.md`: all ten final non-Correct audit rows.

## Related-work placement

- Long-context motivation: [Lost in the Middle](https://arxiv.org/abs/2307.03172)
- Memory management: [MemGPT](https://arxiv.org/abs/2310.08560)
- Long-term memory architecture: [LongMem](https://arxiv.org/abs/2306.07174)
- Memory-agent evaluation: [MemoryAgentBench](https://arxiv.org/abs/2507.05257)
- Retrieval and generation evaluation: [RAG evaluation survey](https://arxiv.org/abs/2504.14891)

Expanded notes are in `RELATED_WORK_NOTES.md`.

## Before manuscript submission

- Obtain independent human confirmation of the manual labels.
- Manually audit the additional automated repetitions in
  `results/repeat_runs.csv` before pooling them.
- Decide whether the paper reports the saved replay alone or a pre-specified
  multi-run estimate with uncertainty intervals.
- Preserve the exact benchmark question set, memory table, scoring rubric,
  raw responses, and figure-generation commands as supplementary material.
- Do not describe the current evidence as general model superiority.
