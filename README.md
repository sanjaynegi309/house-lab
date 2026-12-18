# House Lab
A FastAPI app serving plain HTML, CSS and JavaScript. The prices are fictional.

## First run
Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and open a terminal
in the extracted house-lab directory. Use uv 0.13.13 to match the classroom examples.
The first setup needs network access to download Python if missing and resolve packages.

```sh
uv python install 3.12
uv sync
uv run --locked uvicorn backend.main:app --reload
```

Open http://localhost:8000 and click Estimate price. For 1,000 square feet and two bedrooms
expect ₹54,00,000. Visit /health and /docs. Press Ctrl+C to stop the server.
Keep this starter local. It has no authentication.

## What to commit
The first sync creates uv.lock and .venv. Commit pyproject.toml, .python-version
and uv.lock with the source. Leave .venv and .env out of Git.
On a new clone that already has uv.lock, use `uv sync --locked`.
There is no activation step. Run commands through `uv run --locked`.
Use `uv add PACKAGE` or `uv remove PACKAGE` to change dependencies and commit
the updated manifest and lockfile together.
