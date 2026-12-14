# Contributing

Thank you for checking out this repository for **BACSE205 – Fundamentals of AI and ML Lab**.

## Adding New Assessments

1. Create a new top-level folder following the naming convention:
   `assessment-<number>-<short-topic>/` (e.g., `assessment-02-search-algorithms/`).
2. Include inside each assessment folder:
   - `README.md` with problem statement and run instructions
   - Modular Python source code
   - `tests/` with `unittest` cases
   - `docs/` for lab reports
3. Update the Assessments table in the root `README.md`.

## Running Checks Locally

```powershell
python -m unittest discover -s assessment-01-ai-assistant/tests -t assessment-01-ai-assistant -v
```
