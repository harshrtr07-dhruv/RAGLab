import hashlib
import io
import zipfile

import pytest

from raglab.ingest import fetch
from raglab.ingest.fetch import Source, parse_sources, release_text

ROW = "| a_en.pdf | [Title](https://x.gov.in/a%20b.pdf) | en | PIB | Free | `{sha}` |"


def test_parse_sources_reads_rows_and_ignores_other_text():
    text = "# Sources\n| File | Title |\n| --- | --- |\n" + ROW.format(sha="a" * 64)
    assert parse_sources(text) == [Source("a_en.pdf", "https://x.gov.in/a%20b.pdf", "a" * 64)]
    assert parse_sources(ROW.format(sha="-"))[0].sha256 is None


def test_parse_sources_rejects_bad_and_duplicate_rows():
    with pytest.raises(ValueError, match="Badly formed"):
        parse_sources(ROW.format(sha="abc"))
    with pytest.raises(ValueError, match="same file name"):
        parse_sources("\n".join([ROW.format(sha="-")] * 2))


def test_release_text_keeps_only_the_release_body():
    page = (
        "<div>menu</div><div class='pibReleaseBody'><p>पीएम <b>विश्वकर्मा</b></p>"
        "<script>x()</script><div><ul><li>एक</li><li>दो</li></ul></div>"
        "<table><tr><td>राशि</td><td>5&nbsp;%</td></tr></table></div><div>footer</div>"
    )
    assert release_text(page) == "पीएम विश्वकर्मा\nएक\nदो\nराशि 5 %\n"
    with pytest.raises(ValueError, match="no release text"):
        release_text("<div>blocked</div>")


def test_fetch_checks_hash_and_does_not_save_changed_files(tmp_path, monkeypatch):
    content = b"%PDF-1.7 test"
    monkeypatch.setattr(fetch, "download", lambda url: content)
    good = Source("good.pdf", "https://x", hashlib.sha256(content).hexdigest())
    changed = Source("changed.pdf", "https://x", "0" * 64)

    assert fetch.fetch(good, tmp_path) == (True, "downloaded")
    assert fetch.fetch(good, tmp_path) == (True, "already here")
    assert fetch.fetch(changed, tmp_path)[0] is False
    assert [p.name for p in tmp_path.iterdir()] == ["good.pdf"]


def test_fetch_rejects_pages_that_are_not_pdfs(tmp_path, monkeypatch):
    monkeypatch.setattr(fetch, "download", lambda url: b"<html>error</html>")
    assert fetch.fetch(Source("a.pdf", "https://x", None), tmp_path)[0] is False
    assert not list(tmp_path.iterdir())


def test_fetch_scifact_checks_hash_then_unpacks(tmp_path, monkeypatch):
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        for name in fetch.SCIFACT_FILES:
            archive.writestr(f"scifact/{name}", name)
    monkeypatch.setattr(fetch, "download", lambda url: buffer.getvalue())

    assert fetch.fetch_scifact(tmp_path)[0] is False
    assert not list(tmp_path.iterdir())

    digest = hashlib.sha256(buffer.getvalue()).hexdigest()
    monkeypatch.setattr(fetch, "SCIFACT_SHA256", digest)
    assert fetch.fetch_scifact(tmp_path) == (True, "downloaded")
    assert (tmp_path / "qrels/test.tsv").read_text() == "qrels/test.tsv"
    assert fetch.fetch_scifact(tmp_path) == (True, "already here")
