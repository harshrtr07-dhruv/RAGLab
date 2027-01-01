"""Download the raw corpus listed in data/SOURCES.md, and the SciFact dataset.

Run ``python -m raglab.ingest.fetch``. Each table row names a file, its link and the SHA-256 of the
saved file, so both laptops end up with identical documents. For a new row, put ``-`` as the hash:
the command prints the real one to paste in.
"""

import hashlib
import io
import re
import shutil
import subprocess
import sys
import zipfile
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path

SOURCES = Path("data/SOURCES.md")
RAW_DIR = Path("data/raw/corpus1")
SCIFACT_URL = "https://public.ukp.informatik.tu-darmstadt.de/thakur/BEIR/datasets/scifact.zip"
SCIFACT_SHA256 = "536e14446a0ba56ed1398ab1055f39fe852686ecad24a6306c80c490fa8e0165"
SCIFACT_DIR = Path("data/raw/scifact")
SCIFACT_FILES = ("corpus.jsonl", "queries.jsonl", "qrels/test.tsv", "qrels/train.tsv")
ROW = re.compile(
    r"^\| (?P<name>[\w-]+\.(?:pdf|txt)) \| \[[^\]]+\]\((?P<url>https://[^)\s]+)\) \|"
    r".*\| `(?P<sha>[0-9a-f]{64}|-)` \|$"
)
PIB_BODY_ID = "pibReleaseBody"
BLOCK_TAGS = {"p", "div", "li", "tr", "h1", "h2", "h3", "h4", "h5", "h6", "table", "ul", "ol"}
CELL_TAGS = {"td", "th"}
SKIP_TAGS = {"script", "style"}


@dataclass(frozen=True)
class Source:
    name: str
    url: str
    sha256: str | None


def parse_sources(markdown: str) -> list[Source]:
    """Read the document rows. A row that looks like a document but does not parse is an error."""
    sources = []
    for line in markdown.splitlines():
        if match := ROW.match(line):
            sha = match["sha"]
            sources.append(Source(match["name"], match["url"], None if sha == "-" else sha))
        elif re.match(r"^\| [\w-]+\.(pdf|txt) \|", line):
            raise ValueError(f"Badly formed row in SOURCES.md: {line}")
    names = [s.name for s in sources]
    if len(names) != len(set(names)):
        raise ValueError("Two rows in SOURCES.md use the same file name")
    return sources


class _ReleaseParser(HTMLParser):
    """Collect the text inside the PIB release body, starting a new line at each block tag."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.depth = 0  # number of open <div>s, counted from the release body
        self.skipping = 0

    def handle_starttag(self, tag, attrs):
        if self.depth == 0:
            if tag == "div" and PIB_BODY_ID in (dict(attrs).get("class") or "").split():
                self.depth = 1
            elif tag == "div" and dict(attrs).get("id") == PIB_BODY_ID:
                self.depth = 1
            return
        if tag == "div":
            self.depth += 1
        if tag in SKIP_TAGS:
            self.skipping += 1
        if tag in BLOCK_TAGS or tag == "br":
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if self.depth == 0:
            return
        if tag in SKIP_TAGS:
            self.skipping = max(0, self.skipping - 1)
        if tag in CELL_TAGS:
            self.parts.append(" ")
        if tag in BLOCK_TAGS:
            self.parts.append("\n")
        if tag == "div":
            self.depth -= 1

    def handle_data(self, data):
        if self.depth and not self.skipping:
            self.parts.append(re.sub(r"\s+", " ", data))


def release_text(page: str) -> str:
    """Return the plain text of a PIB press release page."""
    parser = _ReleaseParser()
    parser.feed(page)
    lines = (re.sub(r"\s+", " ", line).strip() for line in "".join(parser.parts).split("\n"))
    text = "\n".join(line for line in lines if line)
    if not text:
        raise ValueError("no release text found on the page")
    return text + "\n"


def _curl() -> str:
    # Some government sites leave out part of their certificate chain. Python then refuses to
    # connect, but the curl that ships with Windows can complete the chain.
    windows_curl = Path("C:/Windows/System32/curl.exe")
    found = str(windows_curl) if windows_curl.exists() else shutil.which("curl")
    if not found:
        raise RuntimeError("curl is not installed")
    return found


def download(url: str) -> bytes:
    options = ["-sSL", "--fail", "--retry", "2", "--retry-all-errors", "-m", "180"]
    command = [_curl(), *options, "-A", "Mozilla/5.0", url]
    result = subprocess.run(command, capture_output=True, check=False)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.decode(errors="replace").strip())
    return result.stdout


def fetch(source: Source, raw_dir: Path) -> tuple[bool, str]:
    """Save one document. Returns (succeeded, message). Never overwrites an existing file."""
    path = raw_dir / source.name
    if path.exists():
        content = path.read_bytes()
        status = "already here"
    else:
        try:
            content = download(source.url)
            if path.suffix == ".txt":
                content = release_text(content.decode("utf-8")).encode("utf-8")
            elif b"%PDF" not in content[:1024]:
                return False, "the link did not return a PDF"
        except (RuntimeError, ValueError) as error:
            return False, str(error)
        status = "downloaded"
    digest = hashlib.sha256(content).hexdigest()
    if source.sha256 and digest != source.sha256:
        return False, f"{status}, but the content differs from SOURCES.md (got {digest})"
    if not path.exists():
        path.write_bytes(content)
    return True, status if source.sha256 else f"{status}, sha256 {digest}"


def fetch_scifact(target: Path) -> tuple[bool, str]:
    """Download and unpack SciFact, which we use only to check our metrics."""
    if all((target / name).exists() for name in SCIFACT_FILES):
        return True, "already here"
    try:
        content = download(SCIFACT_URL)
    except RuntimeError as error:
        return False, str(error)
    digest = hashlib.sha256(content).hexdigest()
    if digest != SCIFACT_SHA256:
        return False, f"the content has changed (got {digest})"
    with zipfile.ZipFile(io.BytesIO(content)) as archive:
        for name in SCIFACT_FILES:
            path = target / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(archive.read(f"scifact/{name}"))
    return True, "downloaded"


def main() -> int:
    sources = parse_sources(SOURCES.read_text(encoding="utf-8"))
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(lambda s: fetch(s, RAW_DIR), sources))
    for source, (ok, message) in zip(sources, results, strict=True):
        print(f"{'ok  ' if ok else 'FAIL'} {source.name}: {message}")
    failures = sum(not ok for ok, _ in results)
    print(f"{len(sources) - failures} of {len(sources)} documents ready in {RAW_DIR.as_posix()}")
    scifact_ok, message = fetch_scifact(SCIFACT_DIR)
    print(f"{'ok  ' if scifact_ok else 'FAIL'} SciFact: {message}")
    return 1 if failures or not scifact_ok else 0


if __name__ == "__main__":
    sys.exit(main())
