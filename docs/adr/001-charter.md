# ADR-001: Project charter

**Status:** Proposed · **Task:** P0-4 · **Owner:** Partner A · **Reviewer:** Partner B

## Context

Most RAG projects choose a chunk size, an embedding model and a search method by guesswork. They
rarely check whether those choices were good. Two people have about 10 weeks, at roughly 13 hours
each per week, so the scope has to be fixed before the building starts.

## Decision

Build RAGLab: a tool that takes a set of documents and test questions, runs many RAG
configurations the same way, and reports which works best, by how much, and whether the gap is
larger than noise.

### In scope

- Main corpus: 30 to 50 Indian government scheme documents, some with Hindi text.
- About 200 human-checked questions: 60 for choosing settings (dev), 140 for final results (test).
- Factors tested: chunk size and overlap, embedding model, search mode (dense, BM25, hybrid) and
  reranker.
- Stage 1 screens about 160 configurations on retrieval only. Stage 2 runs the best 10 to 12 in
  full, with generated answers.

### Out of scope for version 1

- A chat interface. The only interfaces are the results dashboard and the annotation tool.
- Training or fine-tuning embedding models.
- Graph RAG, multi-hop or agentic retrieval.
- Production scale.

### What we measure

| Area | Metrics |
| --- | --- |
| Retrieval | Recall@k, MRR, nDCG@k, and recall within a fixed token budget |
| Answers | Faithfulness, correctness, and refusing when the answer is not in the documents |
| System | Latency (median and 95th percentile), index size, memory, cost per 1,000 queries |

### Done means

1. Our nDCG@10 on the public SciFact dataset is within about 2 points of the published figure.
2. At least 200 questions are human-checked, and our agreement (Cohen's kappa) is 0.6 or higher.
3. A perfect retriever scores 1.0 and a random one scores near chance.
4. At least 150 configurations are screened and 10 run in full, all with 95% confidence intervals.
5. The LLM judge agrees with human labels at kappa 0.6 or higher, or we report the shortfall.
6. One command regenerates the main results table.
7. The dashboard can go from a table row down to a single question.
8. Automated checks run on every change and fail if quality drops.
9. The README, findings and article are published.
10. Both partners can explain every module without notes.

## Consequences

- Settings are chosen on the dev questions only. The test questions are for reporting.
- If two configurations are too close to separate, we report a tie.
- New ideas get the `later` label instead of joining version 1.
- If we fall behind, we cut in this order: the second corpus, the sentence-window chunker, the
  larger reranker and multilingual embedder, then polish on the quality gate.

## Open questions

- **When do we write the metrics?** The plan puts them in Week 5, but the Week 3 checks need Recall,
  MRR and nDCG. Proposal: write those three in Week 3.
- **Which answers validate the judge?** Labelling is in Week 5, but the Stage 2 answers it should
  sample come in Week 7. Proposal: generate 60 answers from the dev questions in Week 5.
- **Where do heavy jobs run?** One laptop has 4 GB of memory and the other has 16 GB. Task P0-7
  decides.
