from assistant.models import Subject
from assistant.ui import (
    BOLD, CYAN, GREEN, RESET, YELLOW,
    print_header, print_panel, print_table, progress_bar,
)

TIME_WINDOWS = {
    "Morning": ["06:00 - 07:00", "07:15 - 08:15", "08:30 - 09:30", "10:00 - 11:00", "11:15 - 12:15", "12:30 - 13:30"],
    "Afternoon": ["14:00 - 15:00", "15:15 - 16:15", "16:30 - 17:30", "18:00 - 19:00", "19:15 - 20:15", "20:30 - 21:30"],
    "Evening": ["17:00 - 18:00", "18:15 - 19:15", "19:30 - 20:30", "21:00 - 22:00", "22:15 - 23:15", "23:30 - 00:30"],
}


class StudyTimetableAgent:
    def compute_priority(self, subject: Subject) -> float:
        mastery_gap = (100 - subject.mastery) / 100.0
        urgency = 1.0 / max(subject.days_to_exam, 1)
        score = (
            (mastery_gap * 40.0)
            + (subject.difficulty * 6.0)
            + (subject.credits * 4.0)
            + (urgency * 50.0)
        )
        return round(score, 2)

    def recommend_mode(self, subject: Subject) -> str:
        if subject.days_to_exam <= 3:
            return "Active Recall + Past Papers"
        if subject.mastery < 50:
            return "Concept Building + Guided Examples"
        if subject.difficulty >= 4:
            return "Problem Solving + Practice Sets"
        return "Quick Revision + Flashcards"

    def generate_timetable(
        self,
        subjects: list[Subject],
        daily_hours: float,
        preferred_window: str = "Morning",
        days: int = 5,
    ) -> dict:
        if preferred_window not in TIME_WINDOWS:
            preferred_window = "Morning"

        slots_per_day = max(1, min(int(daily_hours), len(TIME_WINDOWS[preferred_window])))
        ranked = sorted(
            [(self.compute_priority(s), s) for s in subjects],
            key=lambda item: item[0],
            reverse=True,
        )

        total_slots = slots_per_day * days
        total_priority = sum(p for p, _ in ranked) or 1.0

        allocations: dict[str, int] = {s.code: 0 for _, s in ranked}
        if total_slots >= len(ranked):
            for _, s in ranked:
                allocations[s.code] = 1
            remaining = total_slots - len(ranked)
        else:
            remaining = total_slots

        for _, s in ranked:
            if remaining <= 0:
                break
            p = self.compute_priority(s)
            extra = round((p / total_priority) * (total_slots - len(ranked))) if total_slots >= len(ranked) else 0
            add = min(extra, remaining)
            allocations[s.code] += add
            remaining -= add

        idx = 0
        while remaining > 0:
            _, s = ranked[idx % len(ranked)]
            allocations[s.code] += 1
            remaining -= 1
            idx += 1

        session_pool = []
        temp_counts = dict(allocations)
        while sum(temp_counts.values()) > 0:
            for _, s in ranked:
                if temp_counts[s.code] > 0:
                    session_pool.append(s)
                    temp_counts[s.code] -= 1

        day_names = [f"Day {i + 1}" for i in range(days)]
        timetable: dict[str, list[dict]] = {}
        pool_idx = 0
        for day in day_names:
            day_sessions = []
            for slot_idx in range(slots_per_day):
                subj = session_pool[pool_idx]
                pool_idx += 1
                day_sessions.append({
                    "time": TIME_WINDOWS[preferred_window][slot_idx],
                    "code": subj.code,
                    "subject": subj.name,
                    "strategy": self.recommend_mode(subj),
                })
            timetable[day] = day_sessions

        covered_subjects = sum(1 for c in allocations.values() if c > 0)
        coverage_pct = round((covered_subjects / len(subjects)) * 100, 1)

        return {
            "ranked": ranked,
            "allocations": allocations,
            "timetable": timetable,
            "slots_per_day": slots_per_day,
            "total_slots": total_slots,
            "coverage_pct": coverage_pct,
        }


def display_result(result: dict, preferred_window: str) -> None:
    print_panel(
        "Schedule Summary",
        [
            f"Preferred Window : {preferred_window}   |   Slots/Day : {result['slots_per_day']}   |   Total Slots : {result['total_slots']}",
            f"Subject Coverage : {progress_bar(result['coverage_pct'])}",
        ],
    )

    priority_rows = []
    for rank, (score, subj) in enumerate(result["ranked"], start=1):
        slots = result["allocations"][subj.code]
        priority_rows.append([
            f"#{rank}",
            subj.code,
            subj.name,
            f"{score:.2f}",
            progress_bar(subj.mastery, width=10),
            f"{subj.days_to_exam}d",
            f"{GREEN}{slots} hr(s){RESET}",
        ])
    print_table(
        ["Rank", "Code", "Subject", "Priority", "Mastery", "Exam", "Allocated"],
        priority_rows,
        title="Subject Priority Ranking",
    )

    schedule_rows = []
    for day, sessions in result["timetable"].items():
        for idx, sess in enumerate(sessions):
            day_label = f"{BOLD}{CYAN}{day}{RESET}" if idx == 0 else ""
            schedule_rows.append([
                day_label,
                sess["time"],
                f"{YELLOW}{sess['code']}{RESET}",
                sess["subject"],
                sess["strategy"],
            ])
    print_table(
        ["Day", "Time Slot", "Code", "Subject", "Recommended Strategy"],
        schedule_rows,
        title="Recommended Study Timetable",
    )


def run_tests() -> None:
    agent = StudyTimetableAgent()

    print_header("App 1: Study Timetable Recommendation AI Agent", "TC1 - Balanced Week with Urgent Exam (Morning)")
    tc1_subjects = [
        Subject("BACSE205", "Fundamentals of AI & ML", credits=4, difficulty=4, mastery=55, days_to_exam=3),
        Subject("BCSE202L", "Data Structures & Algorithms", credits=4, difficulty=5, mastery=70, days_to_exam=10),
        Subject("BCSE302L", "Database Management Systems", credits=3, difficulty=3, mastery=80, days_to_exam=14),
        Subject("BMAT202L", "Probability & Statistics", credits=4, difficulty=4, mastery=45, days_to_exam=7),
    ]
    display_result(agent.generate_timetable(tc1_subjects, daily_hours=4, preferred_window="Morning", days=3), "Morning")

    print_header("App 1: Study Timetable Recommendation AI Agent", "TC2 - Exam Crunch Week (Evening, High Load)")
    tc2_subjects = [
        Subject("BACSE205", "Fundamentals of AI & ML", credits=4, difficulty=5, mastery=35, days_to_exam=2),
        Subject("BCSE202L", "Data Structures & Algorithms", credits=4, difficulty=5, mastery=40, days_to_exam=4),
        Subject("BCSE303L", "Operating Systems", credits=4, difficulty=4, mastery=50, days_to_exam=5),
        Subject("BCSE302L", "Database Management Systems", credits=3, difficulty=3, mastery=65, days_to_exam=6),
        Subject("BENG102P", "Technical Communication", credits=2, difficulty=2, mastery=85, days_to_exam=9),
    ]
    display_result(agent.generate_timetable(tc2_subjects, daily_hours=5, preferred_window="Evening", days=3), "Evening")

    print_header("App 1: Study Timetable Recommendation AI Agent", "TC3 - Constrained Time Budget (1 hr/day, Afternoon)")
    tc3_subjects = [
        Subject("BACSE205", "Fundamentals of AI & ML", credits=4, difficulty=4, mastery=30, days_to_exam=2),
        Subject("BCSE202L", "Data Structures & Algorithms", credits=4, difficulty=4, mastery=60, days_to_exam=8),
        Subject("BCSE302L", "Database Management Systems", credits=3, difficulty=3, mastery=75, days_to_exam=12),
    ]
    display_result(agent.generate_timetable(tc3_subjects, daily_hours=1, preferred_window="Afternoon", days=2), "Afternoon")


if __name__ == "__main__":
    run_tests()
