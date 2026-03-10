# AI Experts Assignment (Python)

This assignment evaluates your ability to:

- set up a small Python project to run reliably (locally + in Docker),
- pin dependencies for reproducible installs,
- write focused tests to reproduce a bug,
- implement a minimal, reviewable fix.

## What you will do

### 1) Dockerfile (required)

Create a `Dockerfile` so the project can run the test suite in a non-interactive, CI-style environment.

Requirements:

- requirements.txt exists and is used during build (pip install -r requirements.txt)
- pytest must be included/pinned in requirements.txt
- The image must run tests by default (use: `CMD ["python", "-m", "pytest", "-v"]`).
- The build must install dependencies from `requirements.txt`.

### 2) requirements.txt (required)

Create a `requirements.txt` with pinned versions, using this format:

- `package==x.y.z`

### 3) README updates (required)

Update this README to include:

- how to run the tests locally,
- how to build and run tests with Docker.


### Running tests (local)

These steps assume you have Python 3.8+ installed. You can run the tests directly if you have `pytest` available, or create an isolated virtual environment (recommended).

1. Create and activate a virtual environment (optional but recommended):

```bash
python3 -m venv .env
source .env/bin/activate
```

2. Install pinned dependencies:

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

3. Run the test suite:

```bash
pytest -v
# or, explicitly via the venv python:
python -m pytest -v
```

Notes:
- If you prefer not to create a venv, ensure `pytest` and `requests` are installed globally.
- Use `-q` for quiet output or `-k <expr>` to run a subset of tests.


### Running tests with Docker

A Docker image is provided that installs dependencies from `requirements.txt` and runs the tests by default. Build and run the image like this:

```bash
# Build the image (run from the repository root)
docker build -t ai-experts-assignment-3:latest .

# Run the image (the container runs pytest by default)
docker run --rm ai-experts-assignment-3:latest
```

If you want to run an interactive shell inside the image for debugging:

```bash
docker run --rm -it --entrypoint /bin/sh ai-experts-assignment-3
```


### 4) Find + fix a bug (required)

There is a bug somewhere in this repository.

Your tasks:

- Identify the bug.
- Apply the smallest possible fix to make the tests pass.
- Keep the change minimal and reviewable (no refactors).

## Constraints

- Keep changes minimal and reviewable.
- Do not refactor unrelated code.
- Do not introduce extra tooling unless required.
- You may add tests and the smallest code change needed to fix the bug.

### 5) EXPLANATION.md (required)

Create `EXPLANATION.md` (max 250 words) containing:

- **What was the bug?**
- **Why did it happen?**
- **Why does your fix solve it?**
- **One realistic case / edge case your tests still don’t cover**

## Submission

- Submit a public GitHub repository URL containing your solution to the Google form link provided.
