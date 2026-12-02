# Selective Memory in AI Agents: A Benchmark for Long-Term Project Support

## Title Page

**Title:** Selective Memory in AI Agents: A Benchmark for Long-Term Project Support

**Authors:** Ege Uysal (1), Joyonna Gamble-George (2)

**Affiliations:**

1. Adlai E. Stevenson High School, Lincolnshire, Illinois, United States
2. Yale School of Public Health, New Haven, Connecticut, United States

**Senior mentor:** Joyonna Gamble-George

**Adult submitting author:** Joyonna Gamble-George

## Summary (Abstract)

AI agents might be used in environments where the working context is constantly changing. This study analyzes whether selective memory can improve an agent’s ability to work with current, outdated, updated, and canceled project contexts. We compared large-context prompting, traditional TF-IDF RAG, and selective memory using a software project with 90 simulated events and 30 questions. We used the GPT-5.6 Sol model developed by OpenAI at medium reasoning. Selective memory was the most accurate method, answering 27 out of 30 questions correctly (90.0%), while large context answered 26 out of 30 (86.7%), and RAG answered 24 out of 30 (80.0%). However, selective memory was the slowest method, and RAG was the fastest. The results suggest that organizing current and past information for AI agents may help them eliminate confusion caused by outdated or canceled information, reducing hallucinations. The study used a small simulated dataset and a single model; therefore, other studies should test selective memory across various AI models, trials, and more advanced memory architectures.

## Introduction

AI agents have large context windows. However, having more context doesn’t mean the AI agent can use it correctly. Liu et al. found that AI agents performed worse when the required information was placed in the middle of a long prompt, whereas they performed better when it was at the beginning or the end. Therefore, long-context access doesn’t solve retrieval and reasoning problems on its own (1).

To fix this problem, researchers and developers often give an AI agent a memory architecture. Packer et al. created MemGPT, a tool that organizes information into multiple memory levels, thereby enabling an AI agent to manage memory and context beyond the existing context window (2). Similarly, Wang et al. developed LongMem, another tool that uses a memory encoder and a retrieval algorithm to enable AI agents to access past information (3). These studies show that organizing context into a memory architecture can make AI agents more persistent by enabling them to focus on different evaluation tasks and advanced architectures.

On the other hand, memory evaluation is becoming more important. Hu et al. argue that AI agents with memory should be tested on accurate retrieval, efficient learning from new information, understanding long-term connections between memory items, and selectively forgetting information by purging stale data (4). Similarly, RAG retrieval highlights that retrieval quality, answer correctness, accuracy, and efficiency should be measured separately to ensure AI agents are compared fairly since retrieving needed information doesn’t always help the AI agent answer the question correctly (5).

This project introduces a project-management-focused benchmark to study the efficiency and accuracy of AI agents across various memory architectures. It uses a simulated software project containing 90 events and 30 questions about changing requirements, task ownership, blockers, outdated information, and canceled work. The benchmark compares three memory architectures: large-context prompting, traditional TF-IDF RAG, and selective memory. The research question is whether selective memory improves the accuracy of an AI agent when project information is changing, outdated, or canceled. We hypothesized that selective memory would be more accurate and have fewer errors due to outdated information than the other 2 approaches, because it separates new information from older or irrelevant information.

## Research question

Does selective memory improve an AI agent's ability to answer questions about changing, outdated, and canceled project information?

## Hypothesis

An AI agent using selective memory will produce more accurate and complete answers with fewer outdated information errors than standard RAG or large-context prompting, because it preserves current decisions while reducing confusion from outdated or irrelevant context.

## Results

Selective memory was the most accurate of the 3, answering 27 out of 30 questions correctly (90.0%). On the other hand, the large context group answered 26 out of 30 questions correctly for an accuracy of 86.7%. Lastly, the RAG system answered 24 out of 30 questions correctly, for an accuracy of 80% (Table 1; Figure 1).

### Audited comparison of the three approaches

| Approach               | Correct | Partially correct | Incorrect | Accuracy |
| ---------------------- | ------: | ----------------: | --------: | -------: |
| Large context          |   26/30 |                 3 |         1 |    86.7% |
| Traditional TF-IDF RAG |   24/30 |                 5 |         1 |    80.0% |
| Selective memory       |   27/30 |                 2 |         1 |    90.0% |

Selective memory was the overall accuracy winner, while RAG was the fastest approach. The large context had 4 wrong answers, and the selective memory had 3. In the canceled category, selective memory made zero mistakes, while both large context and RAG made one mistake.

Selective memory performed best on questions involving ownership changes, blocker transitions, and canceled features because it was given the specific table that contained these items. It was the most accurate approach, with accurate results for Q16, Q17, and Q25; the main error was in Q23.

RAG pulled at least one supporting event for 28 out of 30 questions; it fully pulled the correct supporting events for 23 questions and a partial set for the remaining 5, and did not pull any events for 2 questions.

In addition, both selective memory and large context were slower than RAG, with RAG taking 108.809 seconds, large context 150.057 seconds, and selective memory 217.326 seconds.

![Audited accuracy across the three approaches](https://raw.githubusercontent.com/egeuysall/selective-memory-benchmark/main/visual_benchmark/benchmark.svg)

## Discussion

The benchmark results show that selective memory in AI agents can help manage an evolving project context. Even though it is slower, its accuracy is thanks to the explicitly separated table. This may reduce hallucinations caused by stale data and canceled features in AI agents' memory.

Selective memory was not perfect. Its Q23 error shows that remembering the correct topic is not the same as identifying the exact source events. Its partially correct answers also show that a memory table can still contain too much related information or confuse details involving multiple owners. Selective memory is useful for reasoning, but it does not guarantee a perfect answer every time.

RAG had important strengths compared to the other 2 ways; it was the fastest method, and it retrieved supporting events for the majority of questions. However, the retrieved information was not always correct, and it did not always help the AI agent to answer the question correctly. The pulled context often lacked an important event needed to answer the question correctly.

Large-context prompting provided access to the full project context, allowing the model to answer questions correctly. However, the model had to work harder to find the needed information among all the given data, making it more vulnerable to stale context poisoning and causing the run to take longer.

As a result, selective memory produced the most accurate answers, even though it took the model longer to answer the questions. However, this experiment does not prove that selective memory is always better than large-context prompting or RAG.

In this study, selective memory was the most accurate memory architecture at 27/30 (90.0%), while RAG was the fastest approach. The results are consistent with the idea that long-context prompting alone may not be the most reliable retrieval method (1), which connects to how changing the project context can contain outdated and canceled information. Therefore, explicitly organizing memory can help AI agents sustain context more accurately over time (2, 3). By checking what’s updated and what’s stale, and forgetting the latter, this study provides an example of memory architectures in recent research (4). Also, separating RAG retrieval from final accuracy aligns with recommended RAG practices and yields more accurate results (5).

Although the benchmark was small and simulated, it isolates specific memory behaviors that future studies can test with larger datasets, more models, and advanced memory architectures.

## Limitations

This experiment used a dataset comprising 90 project events and 30 questions, so the results may not generalize to other companies or other types of long-term AI agent tasks.

The RAG system used a simple TF-IDF retriever, returning five events. More advanced embedding-based or hybrid retrieval systems might perform differently. Selective memory was implemented as an explicit structured table, so the comparison does not represent every possible memory architecture.

## Future directions

In the future, selective memory should be evaluated on larger datasets and more advanced implementations, with more questions and trials. The benchmark could also be tested on real-life data to get more accurate results.

Also, multiple models with varying levels of reasoning effort could be used to assess the accuracy of selective memory across models. Future experiments should separately measure answer correctness, retrieval coverage, exact source-event accuracy, outdated-information errors, latency, token usage, and actual monetary cost.

The benchmark could also compare selective memory with a memory architecture that combines structured memory and semantic retrieval. Additional questions should test whether an agent can correctly update its memory when requirements change, forget canceled work, preserve exact source provenance, and avoid including irrelevant historical information.

## Materials and Methods

### Study setup

We tested three memory ways for answering questions about a changing software project: large-context prompting, traditional TF-IDF RAG, and selective memory. The benchmark used 90 events that occurred and 30 questions involving changing requirements, task ownership, blockers, canceled work, outdated information, and source-event identification.

The benchmark used the frontier AI model GPT-5.6 Sol developed by OpenAI with medium reasoning. The large context group received the full project history at once, and the RAG system used TF-IDF to select the top 5 most relevant events for each question. The selective memory system used a table with columns for current, updated, outdated, canceled, usable, and ignorable information.

### Dataset

We created a 30-day software project. The dataset had 90 events, E001 through E090. An event contained the task, owner, status, blocker, requirement changes, memory action, validity, replacement event, and notes. Additionally, we had a day 30 table listing 28 project items, along with their current owners, statuses, requirements, active blockers, and supporting event IDs. The events showed how the project evolved, and the current-state table provided the final information needed to answer end-of-project questions. The dataset included current, updated, outdated, canceled, and replaced information.

### Evaluation questions

We tested three memory architectures with 30 questions, Q01 through Q30. The questions asked about task ownership, project status, active blockers, deadline changes, requirement changes, canceled work, outdated information, irrelevant information, multi-event reasoning, and source-event identification. Each question included a correct answer, required keyword groups, outdated keywords, a supporting current-event ID, and a conflicting older-event ID.

### Large-context prompting

In the large-context scenario, the model was given all 90 events along with the 30 evaluation questions. The guidelines made it clear that the answers should rely solely on the provided project details, and any later events would take priority over earlier ones. Additionally, the model was directed to respond to questions as of Day 30 unless a specific question indicated a different timeframe, ensuring it used the latest context. For each question ID, the model provided a single answer. This memory architecture aimed to determine whether having the complete project history was sufficient for the model to track changes without requiring a separate system for retrieval or memory organization.

### Traditional TF-IDF RAG

In the traditional RAG setup, we treated each project event like a searchable document. We started by converting the event text into lowercase tokens and removing common stopwords. Then, we calculated the TF-IDF values for the entire collection of events and for each question. To rank the events, we used cosine similarity, and when ties occurred, we relied on the Event ID to break them. For each question, we pulled the top five highest-ranked events to provide context for the model. We also compared the retrieval coverage against the known supporting event IDs listed in the evaluation file. A question was considered to have full coverage if all supporting events were retrieved, partial coverage if only some were retrieved, and no coverage if none were retrieved.

### Selective memory

The selective-memory table was designed by organizing project events by task and merging that history with the current state table. Each row in the memory included details such as the memory item, its category, current status, original information, updated information, a use-or-ignore label, supporting event IDs, and additional notes. Current rows were marked for use, while outdated, canceled, irrelevant, removed, or replaced information was flagged for exclusion from current-state inquiries. The table kept historical event IDs even if the related information was no longer applicable. If both an earlier fact and a later update were present, the model was directed to prioritize the updated information and treat the earlier data as historical, resulting in a generated table with 94 memory rows.

### Model and execution

All three approaches were tested with GPT-5.6 Sol from OpenAI using medium reasoning. The main command was:

```bash
python3 src/benchmark.py run --mode all --engine codex --top-k 5
```

Each approach used the same 90-event dataset and the same 30 evaluation questions. The question order and dataset order were kept constant, and the RAG condition used five retrieved events per question. The runner saved the model answers, scoring files, selective-memory table, timing metrics, and visual benchmark outputs.

### Scoring and manual review

Initially, answers were evaluated using an automated keyword-based rubric. This rubric transformed each answer to lowercase, scanned for keywords indicating outdated information, and checked for the presence of necessary keyword groups. If an answer included all the required groups, it was marked as correct; if it included only some, it was labeled Incomplete; and if it lacked all required groups, it was incorrect.

Afterward, the saved answers were manually audited using the supporting and conflicting event IDs. This manual review checked every automated answer that wasn’t marked as correct, as well as several potential false positives. It evaluated whether an answer was factually accurate even if it used different phrasing, whether it left out crucial details, whether it relied on outdated or canceled information, and whether it cited the correct source event.

### Timing and token proxy

We tracked the elapsed time for each benchmark and created a character-based token proxy by taking the total number of characters in both the prompt and the answer, dividing it by 4, and rounding up. This proxy gives us a rough idea of how much text each method processed, even though it’s not a precise token count. In the saved replay, the large context had a token proxy of 9,085 and took 150.057 seconds, while the traditional TF-IDF RAG clocked in at 15,236 proxy units and 108.809 seconds. Selective memory, on the other hand, used 12,484 proxy units and took 217.326 seconds.

## References

1. Liu, Nelson F., Lin, Kevin, et al. ‘Lost in the Middle: How Language Models Use Long Contexts’.
2. Packer, Charles, Wooders, Sarah, et al. ‘MemGPT: Towards LLMs as Operating Systems’.
3. Wang, Weizhi, Dong, Li, et al. ‘Augmenting Language Models with Long-Term Memory’.
4. Hu, Yuanzhe, Wang, Yu, et al. ‘Evaluating Memory in LLM Agents via Incremental Multi-Turn Interactions’.
5. Gan, Aoran, Yu, Hao, et al. ‘Retrieval Augmented Generation Evaluation in the Era of Large Language Models: A Comprehensive Survey’.

### Software and project sources

The code and project-created data used in this study are available in the public RecallBench repository: https://github.com/egeuysall/selective-memory-benchmark. The repository contains the benchmark runner, TF-IDF retrieval implementation, selective-memory construction code, scoring scripts, manual-review files, simulated project data, evaluation questions, timing records, and figure-generation files.

## Acknowledgements

### People

No additional non-author contributors were acknowledged.

### Funding and other support

This project received no external funding. The experiments were conducted using the author’s existing access to a computer and software.

## Figures, Tables, and Captions

Figure 1. Audited accuracy across the three approaches. The bars show the percentage of 30 evaluation questions labeled correctly after manual review of the saved benchmark responses. Large-context prompting produced 26/30 correct answers (86.7%), traditional TF-IDF RAG produced 24/30 (80.0%), and selective memory produced 27/30 (90.0%). The additional labels show the number of partially correct and incorrect answers. The benchmark used a simulated 90-event, 30-day project history and GPT-5.6 Sol with medium reasoning. Each approach was tested using the same 30 questions.

Table 1. Manually audited comparison of the three approaches. Each row represents one context strategy tested on the 30-question benchmark. The correct column contains answers that satisfied the manual-review criteria. The partially correct column contains answers with some correct information, but an important omission or mistake. The incorrect column contains answers that did not provide the required information. Accuracy was calculated by dividing the number of correct answers by 30. The table was generated from the final scoring and manual-review files in the project repository.

## Appendix

### Benchmark questions and scoring

Appendix A. Benchmark questions and scoring. The complete 30-question benchmark is included in the public repository. It includes the exact question wording, expected answers, required keyword groups, outdated keywords, supporting current-event IDs, and conflicting historical-event IDs. The repository also contains the automated scoring rules and manual-review categories used to distinguish correct, partially correct, and incorrect answers. The full 90-event dataset, the Day 30 current-state table, and the selective-memory table are included to ensure reproducibility. The files contain simulated project information and do not expose private credentials or confidential data.

### Code and supporting files

Appendix B. Code and supporting files. The code and supporting files for this study are available at https://github.com/egeuysall/selective-memory-benchmark. The repository contains the benchmark runner, TF-IDF retrieval code, selective-memory construction code, scoring and audit scripts, simulated project data, evaluation questions, result tables, timing records, and SVG figures. The repository README provides the commands needed to validate the dataset, run the benchmark, perform the manual audit, and check the visual outputs. No private credentials, personal contact information, or confidential project data are included.
