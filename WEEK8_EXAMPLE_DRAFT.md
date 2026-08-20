# Week 8 Example Draft

> **Example only.** This is a writing template for the Week 8 assignment. Rewrite it in your own words before submitting. It has not been posted to Asana and does not mark Week 8 complete.

## Working title

**Selective Memory in AI Agents: A Benchmark for Long-Term Project Support**

## Study setup

This project compared three approaches for answering questions about a changing software project: large-context prompting, traditional TF-IDF retrieval-augmented generation, and selective memory. The benchmark used 90 fictional project events and 30 evaluation questions involving changing requirements, task ownership, blockers, canceled work, outdated information, and source-event identification.

The benchmark was executed through the authenticated Codex CLI using GPT-5.6 Sol with medium reasoning. Large-context prompting received the full project history. The RAG system used TF-IDF retrieval and selected the top five events for each question. The selective-memory system used a structured memory table that separated current, updated, outdated, canceled, usable, and ignorable information. All three approaches answered the same questions and were evaluated using the same scoring process.

## Results

Selective memory achieved the highest audited accuracy. It answered 27 of 30 questions correctly, for an accuracy of 90.0%. Large-context prompting answered 26 of 30 correctly, for an accuracy of 86.7%. Traditional TF-IDF RAG answered 24 of 30 correctly, for an accuracy of 80.0%.

### Table 1. Audited comparison of the three approaches

| Approach               | Correct | Partially correct | Incorrect | Accuracy |
| ---------------------- | ------: | ----------------: | --------: | -------: |
| Large context          |   26/30 |                 3 |         1 |    86.7% |
| Traditional TF-IDF RAG |   24/30 |                 5 |         1 |    80.0% |
| Selective memory       |   27/30 |                 2 |         1 |    90.0% |

RAG made the most mistakes overall. It had six non-correct answers when partially correct and incorrect answers are combined. Large context had four non-correct answers, while selective memory had three. For the specific canceled or obsolete-information category, large context and RAG each made one error, while selective memory made zero.

Selective memory performed particularly well on questions involving repeated ownership changes, blocker transitions, and canceled features. It was the only approach with the highest audited result on Q16, Q17, and Q25. Its main failure was Q23. The answer discussed the correct keyboard-coverage topic but cited nearby events instead of the exact supporting events E081 and E086. This was an event-provenance error.

RAG retrieved at least one supporting current event for 28 of 30 questions. It retrieved the complete supporting event set for 23 questions, a partial set for 5 questions, and no supporting event for 2 questions. Retrieval coverage and final answer correctness were therefore reported as separate measurements.

RAG was the fastest approach in the saved replay, taking 108.809 seconds. Large context took 150.057 seconds, and selective memory took 217.326 seconds. The token values are estimated proxies rather than exact dollar costs, so these results should not be presented as exact financial costs.

**Main figure:** [Audited accuracy comparison](visual_benchmark/benchmark.svg)

## Discussion

The results suggest that selective memory can help an AI agent manage project information that changes over time. Its structured memory table explicitly separates information that should be used from information that should be ignored. This may reduce confusion caused by outdated requirements, canceled features, and earlier task assignments.

Selective memory was not perfect. Its Q23 error shows that remembering the correct topic is not the same as identifying the exact source events. Its partially correct answers also show that a memory table can still contain too much related information or confuse details involving multiple owners. Selective memory therefore appears useful for current-state reasoning, but it does not guarantee perfect provenance or complete answers.

RAG had two important strengths. First, it was the fastest approach. Second, it retrieved at least one supporting event for most questions. However, retrieving a relevant event did not always produce a correct answer. The retrieved context sometimes omitted an important event or included outdated information. This suggests that retrieval quality and answer-generation quality should be measured separately.

Large-context prompting had access to the entire event history, which allowed it to answer many questions correctly. Its weakness was that the model had to distinguish current facts from a large amount of historical information. This made it more vulnerable to including irrelevant or obsolete details.

Overall, selective memory was the strongest approach on this benchmark's accuracy measure. However, this experiment does not prove that selective memory is always better than large-context prompting or RAG. It shows that selective memory was promising for this specific changing-project dataset and evaluation setup.

## Limitations

This study used a fictional dataset containing 90 project events and 30 questions. The results may not generalize to real software projects, companies, or other types of long-term AI-agent tasks.

The original automated keyword rubric undercounted some answers that were semantically correct but used different wording. A manual audit was therefore used for the publication-facing scores. Manual review improved the fairness of the evaluation, but it also introduced reviewer judgment. Independent human confirmation should be completed before final publication.

The results are based on one saved audited replay. Additional automated repetitions were recorded separately, but they have not yet been manually audited and should not be combined with the main scores.

The RAG system used a simple TF-IDF retriever with five retrieved events. More advanced embedding-based or hybrid retrieval systems might perform differently. Selective memory was implemented as an explicit structured table, so the comparison does not represent every possible memory architecture.

The timing results came from one local run. The token values are character-based estimates, not exact API billing data. Exact monetary cost was not available from the run metadata.

## Future directions

Future studies should evaluate larger datasets with more project events and more questions. The benchmark could also be tested on real or de-identified project histories instead of only fictional events.

A stronger evaluation would use multiple language models, multiple independent runs, blinded human reviewers, and a pre-specified scoring rubric. Future experiments should separately measure answer correctness, retrieval coverage, exact source-event accuracy, outdated-information errors, latency, token usage, and actual monetary cost.

The benchmark could also compare selective memory with hybrid systems that combine structured memory and semantic retrieval. Additional questions should test whether an agent can correctly update its memory when requirements change, forget canceled work, preserve exact source provenance, and avoid including irrelevant historical information.

## Sources and citation notes

The results in this draft come from the project repository, especially:

- [`results/week7_summary.md`](https://github.com/egeuysall/selective-memory-benchmark/blob/main/results/week7_summary.md)
- [`results/week7_final_scoring.csv`](https://github.com/egeuysall/selective-memory-benchmark/blob/main/results/week7_final_scoring.csv)
- [`results/week7_manual_review.csv`](https://github.com/egeuysall/selective-memory-benchmark/blob/main/results/week7_manual_review.csv)
- [`visual_benchmark/benchmark.svg`](https://github.com/egeuysall/selective-memory-benchmark/blob/main/visual_benchmark/benchmark.svg)

Joyonna's Week 7 comments also recommended reading papers such as _Lost in the Middle_, _MemGPT_, _MemoryAgentBench_, _LongMem_, and RAG evaluation research. These sources are useful for the final paper's Background and Related Work sections. They are not required to provide the benchmark numbers in this Week 8 Results section.

## Before submitting

- Rewrite the example in your own voice.
- Confirm that every score matches the current audited table: 26/30, 24/30, and 27/30.
- Confirm the model details: GPT-5.6 Sol with medium reasoning.
- Keep automated scores separate from manually audited scores.
- Do not describe the token proxy as exact USD cost.
- Obtain independent confirmation of the manual labels before calling the results publication-ready.
- Include the audited accuracy figure with the draft.
