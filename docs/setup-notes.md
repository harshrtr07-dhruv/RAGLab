# Setup notes

Run these from the repository root. `uv` downloads Python 3.11 if it is missing, and `uv.lock`
gives both laptops the same package versions.

```
python -m pip install --user uv
python -m uv sync --extra dev
python -m uv run pre-commit install
python -m uv run pytest -q
python -m uv run ruff check .
```

To activate the environment instead of typing `uv run`:

- Windows PowerShell: `.venv\Scripts\Activate.ps1`
- Git Bash on Windows: `source .venv/Scripts/activate`
- macOS or Linux: `source .venv/bin/activate`

## Notes from the first Windows install

- `python -m uv` works even when the `uv` command is not on PATH.
- With MSYS2 installed, uv warns that it cannot use `C:\msys64\...\python.exe`. This is harmless.
- The first install took about 8 minutes. The first model run also downloads about 90 MB.
- Once a model is cached, setting `HF_HUB_OFFLINE=1` skips the network checks.
- Leave at least 5 GB of free disk space before installing.


- Windows: Windows 11
- RAM: 16 GB
- Setup problems: None