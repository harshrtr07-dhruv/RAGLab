"""Cut documents into chunks that know their exact position.

One rule must hold for every chunk of every document::

    doc.text[chunk.start:chunk.end] == chunk.text

Test answers are stored as character positions (see ADR-002), so a wrong position would make every
score wrong without raising an error.
"""

import re
from functools import lru_cache
from typing import Protocol

import tiktoken

from raglab.schema import Chunk, Document

Span = tuple[int, int]  # start and end position in Document.text


class Chunker(Protocol):
    def chunk(self, doc: Document) -> list[Chunk]: ...


@lru_cache(maxsize=1)
def _encoding() -> tiktoken.Encoding:
    return tiktoken.get_encoding("cl100k_base")


def count_tokens(text: str) -> int:
    """Count tokens with one fixed tokenizer, so sizes mean the same for every embedding model."""
    # disallowed_special=() treats text such as "<|endoftext|>" as ordinary characters.
    return len(_encoding().encode(text, disallowed_special=()))


def make_chunk(doc: Document, start: int, end: int) -> Chunk:
    """Build a chunk from positions. Taking the text from the document keeps the rule true."""
    text = doc.text[start:end]
    return Chunk(f"{doc.doc_id}:{start}:{end}", doc.doc_id, start, end, text, count_tokens(text))


class RecursiveChunker:
    """Split at paragraphs first, then lines, then words, until each piece fits the size.

    This makes the same chunks as LangChain's RecursiveCharacterTextSplitter, and the tests compare
    the two. We do not use LangChain directly because it returns text and then searches for where
    the text came from. With overlap, that search failed for 23% to 31% of the chunks in our
    documents. Here every piece is a (start, end) pair from the beginning, so nothing is searched.
    """

    SEPARATORS = ("\n\n", "\n", " ", "")  # "" means between any two characters

    def __init__(self, size: int, overlap: int = 0) -> None:
        """``size`` and ``overlap`` are in tokens.

        A chunk can be a token or two over ``size``: removing the space before its first word
        sometimes makes that word count as more tokens.
        """
        if not 0 <= overlap < size:
            raise ValueError("overlap must be at least 0 and smaller than size")
        self.size = size
        self.overlap = overlap

    def chunk(self, doc: Document) -> list[Chunk]:
        chunks = []
        for start, end in self._split(doc.text, 0, len(doc.text), self.SEPARATORS):
            # Leave out spaces at both ends by moving the positions, not by editing the text.
            piece = doc.text[start:end]
            start += len(piece) - len(piece.lstrip())
            end -= len(piece) - len(piece.rstrip())
            if start < end:
                chunks.append(make_chunk(doc, start, end))
        return chunks

    def _split(self, text: str, start: int, end: int, separators: tuple[str, ...]) -> list[Span]:
        """Cut text[start:end] at the first separator it contains, and join pieces up to size."""
        while separators[0] and separators[0] not in text[start:end]:
            separators = separators[1:]

        result: list[Span] = []
        small: list[Span] = []  # neighbouring pieces waiting to be joined
        for piece in cut(text, start, end, separators[0]):
            if count_tokens(text[slice(*piece)]) < self.size or not separators[0]:
                small.append(piece)
            else:
                # Too big: finish what came before it, then cut it with the next separator.
                result += self._join(text, small)
                small = []
                result += self._split(text, *piece, separators[1:])
        return result + self._join(text, small)

    def _join(self, text: str, pieces: list[Span]) -> list[Span]:
        """Join neighbouring pieces into chunks. Each chunk repeats the end of the one before."""
        result: list[Span] = []
        window: list[tuple[Span, int]] = []  # pieces in the current chunk, with their token counts
        total = 0
        for piece in pieces:
            n_tokens = count_tokens(text[slice(*piece)])
            if window and total + n_tokens > self.size:
                result.append((window[0][0][0], window[-1][0][1]))
                # Drop pieces from the front until the rest is small enough to be the overlap and
                # leaves room for the new piece.
                while window and (total > self.overlap or total + n_tokens > self.size):
                    total -= window.pop(0)[1]
            window.append((piece, n_tokens))
            total += n_tokens
        if window:
            result.append((window[0][0][0], window[-1][0][1]))
        return result


def cut(text: str, start: int, end: int, separator: str) -> list[Span]:
    """Cut text[start:end] before each separator. The pieces touch, so no character is lost."""
    if separator:
        cuts = [start + m.start() for m in re.finditer(re.escape(separator), text[start:end])]
    else:
        cuts = range(start, end)
    edges = [start, *(c for c in cuts if c > start), end]
    return list(zip(edges, edges[1:], strict=False))
