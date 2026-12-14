# BACSE205 – Fundamentals of AI and ML Lab

Lab assessments and projects for **BACSE205 – Fundamentals of AI and ML Lab** at **Vellore Institute of Technology (VIT), Vellore** (Winter Semester 2026–27).

- **Author**: Dhruv Patel (`25BCE0859`)
- **Slot**: `L1+L2`
- **Faculty**: KAUSER AHMED P

## Assessments

| Assessment | Folder | Description | Status |
| :---: | :--- | :--- | :---: |
| 1 | [`assessment-01-ai-assistant`](assessment-01-ai-assistant) | Personal AI Assistant (Study Timetable, Smart Campus, Adaptive AI Tutor) | Completed |

## Repository Structure

```text
.
├── .github/
│   ├── ISSUE_TEMPLATE/
│   ├── workflows/ci.yml
│   ├── dependabot.yml
│   └── PULL_REQUEST_TEMPLATE.md
├── _template/                 # Standard starter layout for new assessments
├── assessment-01-ai-assistant/
│   ├── assistant/
│   ├── docs/
│   ├── tests/
│   ├── main.py
│   └── README.md
├── .gitignore
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
└── SECURITY.md
```

## Quick Start

```powershell
cd assessment-01-ai-assistant
python main.py --all
python -m unittest discover -s tests -v
```

## License

Released under the [MIT License](LICENSE).
