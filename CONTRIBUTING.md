# Contributing

Thank you for checking out this repository for **BACSE205 – Fundamentals of AI and ML Lab**.

## Standard Assessment Structure

Every assessment lives in a numbered top-level folder (`assessment-XX-<topic>/`) with this layout:

```text
assessment-XX-<topic>/
├── docs/          # Editable .docx lab report and screenshots
├── src/           # Domain modules (or a named package like assistant/)
├── tests/         # unittest suite (discovered automatically by CI)
├── main.py        # CLI entry point printing Reg No 25BCE0859
└── README.md      # Problem statement, run, and test instructions
```

## Adding a New Assessment

1. Copy `_template/` to a new folder:
   ```powershell
   Copy-Item -Recurse _template assessment-02-<short-topic>
   ```
2. Implement your modules, `main.py`, and unit tests in `tests/`.
3. Add your lab report to `docs/` and update the Assessments table in the root `README.md`.
4. GitHub Actions CI automatically discovers and tests every `assessment-*/tests/` directory.

## Running Checks Locally

```powershell
python -m compileall -q .
Get-ChildItem -Directory assessment-* | ForEach-Object {
    Push-Location $_.FullName
    python -m unittest discover -s tests -v
    Pop-Location
}
```
