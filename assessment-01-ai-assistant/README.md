# Assessment 1 – Personal AI Assistant (VIT Campus)

Modular Python CLI Personal AI Assistant for **BACSE205 – Fundamentals of AI and ML Lab** featuring three domain agents:

1. **Study Timetable Recommender** (`assistant/agents/timetable.py`): Rule-based priority scoring and multi-day schedule allocation.
2. **Smart Campus Manager** (`assistant/agents/campus.py`): Zone telemetry evaluation for HVAC, daylight-harvesting lighting, idle power shutdown, and crowd management.
3. **Adaptive AI Tutor** (`assistant/agents/tutor.py`): Diagnostic proficiency classification (`Basic`, `Intermediate`, `Advanced`) with tailored lessons, roadmaps, and graded practice checks.

## Run

From `assessment-01-ai-assistant/`:

```powershell
python main.py --all
python -m assistant.agents.timetable
python -m assistant.agents.campus
python -m assistant.agents.tutor
```

## Test

```powershell
python -m unittest discover -s tests -v
```

## Documentation

Editable lab report: [`docs/BACSE205_Assessment1_Report_25BCE0859.docx`](docs/BACSE205_Assessment1_Report_25BCE0859.docx)
