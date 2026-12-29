# ADR-002: Store answer locations as character spans

**Status:** Proposed · **Task:** P0-4 · **Owner:** Partner A · **Reviewer:** Partner B

## Context

To score a search, we need to know where the right answer is. That location is the gold label.
Chunk size is one of the things we test, so the same label must work for every chunk size.

## Options

| Option | Problem |
| --- | --- |
| Store the ID of the chunk holding the answer | Changing the chunk size changes every chunk, so labels must be redone |
| Check whether the answer text appears in the chunk | The same words can appear in the wrong place, and an answer split across chunks is missed |
| Store the document and the answer's start and end characters | Needs exact positions for every chunk |

## Decision

Store each gold label as `doc_id`, `start` and `end`, counted in characters of the cleaned document.
`start` is included and `end` is not, as in Python slicing.

A retrieved chunk is a **hit** when it is from the same document and covers at least 50% of the
gold span.

### Example

The answer is at characters 10,432 to 10,611, so it is 179 characters long.

| Chunk | Overlap with the answer | Covered | Hit? |
| --- | --- | --- | --- |
| 9,900 to 10,500 | 68 characters | 38% | No |
| 10,500 to 11,100 | 111 characters | 62% | Yes |
| 10,300 to 10,900 | 179 characters | 100% | Yes |

The label never changed, although these chunks come from different ways of splitting the document.

## Consequences

- **Every chunk must know its exact position.** `doc.text[chunk.start:chunk.end] == chunk.text` must
  hold for every chunk. If this test fails, we stop and fix it first.
- **Cleaned text is frozen.** Removing one character shifts every later position, so changing the
  cleaner means rebuilding the test set and all results.
- **One hit rule.** A single `is_hit` function is used everywhere.
- **Large chunks have an advantage**, because each covers more text. We also report recall within a
  fixed token budget, which compares chunk sizes at equal cost.
- **50% is a choice.** We also report results for any overlap and for full coverage, to show whether
  the conclusions depend on it.

## Known limitation

Each chunk is judged alone. If an answer is split evenly across three chunks, none covers 50%, so it
counts as a miss even when all three are retrieved. Keeping evidence to one to three sentences makes
this rare. We should count how often it happens at 128 tokens.
