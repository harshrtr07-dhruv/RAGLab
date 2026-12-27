"""Smoke test: the package and its key libraries import and work together."""

import faiss
import numpy as np

import raglab


def test_package_has_version():
    assert raglab.__version__


def test_faiss_finds_the_identical_vector():
    vectors = np.eye(4, dtype="float32")
    index = faiss.IndexFlatIP(4)
    index.add(vectors)
    scores, ids = index.search(vectors[2:3], 1)
    assert ids[0, 0] == 2
    assert scores[0, 0] == 1.0
