from pathlib import Path

import pytest
from langchain_text_splitters import RecursiveCharacterTextSplitter

from raglab.ingest.chunkers import RecursiveChunker, count_tokens
from raglab.schema import Document

SETTINGS = [(size, overlap) for size in (128, 256, 512) for overlap in (0, round(size * 0.15))]

ENGLISH = "\n\n".join(
    f"{n}. An applicant may appeal within {n} days of the order.\nThe office replies in writing."
    for n in range(1, 120)
)
HINDI = "\n\n".join(
    f"{n}. किसान को हर वर्ष 6,000 रुपये मिलते हैं। आवेदन ग्राम पंचायत कार्यालय में जमा करें।"
    for n in range(1, 60)
)
REPEATED = "Name: ____  Date: ____\nYes / No\n" * 300  # a form, where every line looks the same
NO_SPACES = "".join(f"PMKISAN/{n}/2026;" for n in range(400))
SPACES = "\n\n  First   part.  \n\n\n\n" + "word  " * 900 + "\t\n Last part.  \n"
SAMPLES = {
    "english": ENGLISH,
    "hindi": HINDI,
    "repeated": REPEATED,
    "no spaces": NO_SPACES,
    "spaces": SPACES,
}


def make_doc(text):
    return Document(doc_id="abc123def456", title="Sample", text=text, meta={})


def check_chunks(doc, chunks, size, overlap):
    """The rules that every chunker must follow."""
    previous_start, previous_end = -1, 0
    for chunk in chunks:
        assert doc.text[chunk.start : chunk.end] == chunk.text
        assert chunk.chunk_id == f"{doc.doc_id}:{chunk.start}:{chunk.end}"
        # Removing the space before a word can add a token or two, so allow a little extra.
        assert 0 < chunk.n_tokens == count_tokens(chunk.text) <= size + 3
        assert chunk.start > previous_start and chunk.end > previous_end, "chunks go forward"
        assert not doc.text[previous_end : chunk.start].strip(), "no text is skipped"
        assert count_tokens(doc.text[chunk.start : previous_end]) <= (overlap and overlap + 3)
        previous_start, previous_end = chunk.start, chunk.end
    assert not doc.text[previous_end:].strip(), "the end of the document is included"


def check_same_as_langchain(doc, chunks, size, overlap):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=size, chunk_overlap=overlap, length_function=count_tokens
    )
    assert [chunk.text for chunk in chunks] == splitter.split_text(doc.text)


@pytest.mark.parametrize(("size", "overlap"), SETTINGS)
@pytest.mark.parametrize("name", SAMPLES)
def test_chunks_follow_the_rules(name, size, overlap):
    doc = make_doc(SAMPLES[name])
    chunks = RecursiveChunker(size, overlap).chunk(doc)
    assert len(chunks) > 1
    check_chunks(doc, chunks, size, overlap)
    check_same_as_langchain(doc, chunks, size, overlap)


def test_overlap_repeats_the_end_of_the_previous_chunk():
    chunks = RecursiveChunker(128, 19).chunk(make_doc("one two three four " * 200))
    assert any(
        later.start < earlier.end for earlier, later in zip(chunks, chunks[1:], strict=False)
    )


@pytest.mark.parametrize("text", ["", "  \n\n "])
def test_empty_text_gives_no_chunks(text):
    assert RecursiveChunker(128).chunk(make_doc(text)) == []


def test_short_text_gives_one_chunk():
    (chunk,) = RecursiveChunker(128).chunk(make_doc("  A short note.\n"))
    assert (chunk.start, chunk.end, chunk.text) == (2, 15, "A short note.")


def test_overlap_must_be_smaller_than_size():
    with pytest.raises(ValueError, match="overlap"):
        RecursiveChunker(128, 128)


def corpus_files():
    """Cleaned documents, plus the Hindi texts. These are not on GitHub, so there may be none."""
    return [*Path("data/processed").glob("*.txt"), *Path("data/raw/corpus1").glob("*.txt")]


@pytest.mark.skipif(not corpus_files(), reason="the corpus is not downloaded")
@pytest.mark.parametrize(("size", "overlap"), SETTINGS)
def test_every_corpus_document_follows_the_rules(size, overlap):
    chunker = RecursiveChunker(size, overlap)
    for path in corpus_files():
        doc = make_doc(path.read_text(encoding="utf-8"))
        chunks = chunker.chunk(doc)
        check_chunks(doc, chunks, size, overlap)
        check_same_as_langchain(doc, chunks, size, overlap)
