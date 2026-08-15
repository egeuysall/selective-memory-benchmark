# Related Work Notes

These notes organize the papers Joyonna recommended around the claims that
RecallBench can safely make. They are reading notes, not a claim that this
small simulated benchmark reproduces any paper's setting or results.

## Long-context use

[Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172)
studies multi-document question answering and key-value retrieval while
changing where relevant information appears in the input. It motivates the
large-context baseline and supports testing whether a model can use relevant
facts when conflicting history is present. A future extension could place the
same supporting events at different positions and measure positional error.

## Memory management

[MemGPT: Towards LLMs as Operating Systems](https://arxiv.org/abs/2310.08560)
frames memory as virtual context management across different memory tiers. It
is useful conceptual background for explaining why selective memory is a
state-management policy, not only a retrieval shortcut. RecallBench is much
smaller and rule-based, so it should not be described as implementing MemGPT.

[Augmenting Language Models with Long-Term Memory](https://arxiv.org/abs/2306.07174)
describes a long-term memory architecture with a memory encoder, retriever,
and reader. It gives a useful comparison point for future work that replaces
the current explicit memory table with a learned memory component.

## Memory-agent evaluation

[MemoryAgentBench: Evaluating Memory in LLM Agents via Incremental Multi-Turn
Interactions](https://arxiv.org/abs/2507.05257) evaluates memory agents across
accurate retrieval, test-time learning, long-range understanding, and
selective forgetting. Its competency framing is the closest match to this
project. RecallBench currently concentrates on changing project facts,
outdated information, canceled work, event provenance, and current-state
support in one simulated timeline.

## RAG evaluation

[Retrieval Augmented Generation Evaluation in the Era of Large Language Models](https://arxiv.org/abs/2504.14891)
surveys evaluation across system performance, factual accuracy, safety, and
computational efficiency. Its evaluation framing supports reporting RAG
retrieval coverage separately from answer correctness, which is why RecallBench
reports full, partial, no-support, and at-least-one-support counts separately.

## How these papers should appear in the manuscript

- Background: use *Lost in the Middle* to motivate long-context failure risk.
- Related work: use MemGPT and LongMem for memory-management architectures.
- Benchmark design: use MemoryAgentBench to motivate incremental updates and
  selective forgetting as distinct evaluation concerns.
- Methods and Results: use the RAG evaluation survey to justify separating
  retrieval coverage from answer accuracy.
- Limitations: state clearly that RecallBench uses 90 fictional events, 30
  questions, one saved stochastic replay, TF-IDF retrieval, and a manual audit.

The current project therefore offers a focused, inspectable case study rather
than evidence of general superiority across models, datasets, or memory
architectures.
