# Hardware and where heavy jobs run

**Task:** P0-7 · **Status:** Draft. Diya's timings and the final model decision are still missing.

## Machines

| | Harshvardhan's laptop | Diya's laptop |
| --- | --- | --- |
| CPU | Intel Core i3-10110U, 2 cores | To fill in |
| Memory | 3.9 GB, about 0.5 GB free in normal use | 16 GB |
| GPU | None usable (Intel UHD Graphics) | To fill in |
| System | Windows 11 Pro | Windows 11 |

## Timings

To time a machine, run each command once and copy in the last line. The second command downloads
about 440 MB, so run it on Diya's laptop only.

```
python -m uv run python scripts/time_embeddings.py
python -m uv run python scripts/time_embeddings.py BAAI/bge-base-en-v1.5
```

| 1,000 short sentences | Harshvardhan's laptop | Diya's laptop |
| --- | --- | --- |
| all-MiniLM-L6-v2 | 3.9 s | To fill in |
| bge-base-en-v1.5 | Not run: too little free memory | To fill in |

Real chunks are much longer than these sentences, and that changes the speed a lot. On
Harshvardhan's laptop:

| Text length | Embedding with MiniLM | Reranking with MiniLM |
| --- | --- | --- |
| 128 tokens | 24 chunks/s | 25 pairs/s |
| 256 tokens | 13 chunks/s | 12 pairs/s |
| 512 tokens | Not measured: the model stops at 256 | 6 pairs/s |

At 256 tokens, reranking 30 chunks for each of the 60 dev questions takes about 2.5 minutes per
configuration.

## Where jobs run (proposed)

| Job | Where |
| --- | --- |
| Code, tests, chunking, BM25, MiniLM | Either laptop |
| bge-base, bge-reranker-base | Kaggle GPU, with results copied back |
| Generator and judge models | Kaggle GPU. Diya's laptop is the backup for the generator |

Kaggle's [documentation](https://www.kaggle.com/docs/efficient-gpu-usage) gives a free GPU quota of
about 30 hours a week. Check the current GPU types and limits before Stage 2.

## Generator and judge (proposed, not decided)

We choose both **before** seeing any results, so that results cannot influence the choice. The judge
must be a different model from the generator and at least as strong.

| Role | Proposal | Size in Ollama | Why |
| --- | --- | --- | --- |
| Generator | [Llama 3.1 8B](https://ollama.com/library/llama3.1) | 4.9 GB | Small enough for Kaggle or a 16 GB laptop |
| Judge | [Qwen3 14B](https://huggingface.co/Qwen/Qwen3-14B) | 9.3 GB | Larger, from a different company, and its makers list 100+ languages |

Before deciding:

- [ ] Run both on Kaggle and record tokens per second.
- [ ] Ask each one three Hindi questions from our documents and read the answers.
- [ ] Check whether a newer model of the same size is a better choice.
- [ ] Record the decision and the exact model versions here.
