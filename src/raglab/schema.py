"""The basic data types that every part of RAGLab shares."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Document:
    doc_id: str  # first 12 hex characters of the SHA-1 of the file
    title: str
    text: str  # cleaned text; every character position refers to this
    meta: dict


@dataclass(frozen=True)
class Chunk:
    chunk_id: str  # "doc_id:start:end"
    doc_id: str
    start: int  # position of the first character in Document.text
    end: int  # position just after the last character
    text: str
    n_tokens: int  # counted with the reference tokenizer, not the embedding model's own
