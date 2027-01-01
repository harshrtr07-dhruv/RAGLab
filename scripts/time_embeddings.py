"""Time how fast this machine embeds 1,000 short sentences (task P0-7).

python -m uv run python scripts/time_embeddings.py
python -m uv run python scripts/time_embeddings.py BAAI/bge-base-en-v1.5
"""

import platform
import sys
import time

import psutil
from sentence_transformers import SentenceTransformer

model_name = sys.argv[1] if len(sys.argv) > 1 else "sentence-transformers/all-MiniLM-L6-v2"
sentences = [
    f"Applicant number {i} must submit the income certificate within {i % 60 + 1} days."
    for i in range(1000)
]

model = SentenceTransformer(model_name)
model.encode(sentences[:32])  # warm up, so loading is not part of the timing
start = time.perf_counter()
model.encode(sentences, batch_size=32)
seconds = time.perf_counter() - start

print(f"Machine: {platform.processor()}, {psutil.virtual_memory().total / 2**30:.1f} GB RAM")
print(f"Device:  {model.device}")
print(f"{model_name}: {seconds:.1f} s for 1,000 sentences ({1000 / seconds:.0f} per second)")
