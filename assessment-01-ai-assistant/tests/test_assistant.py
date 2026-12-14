import unittest
from assistant.agents.campus import SmartCampusAgent
from assistant.agents.timetable import StudyTimetableAgent
from assistant.agents.tutor import AITutoringAgent
from assistant.models import CampusZone, Subject


class TestStudyTimetableAgent(unittest.TestCase):
    def setUp(self) -> None:
        self.agent = StudyTimetableAgent()

    def test_urgent_exam_gets_highest_priority(self) -> None:
        subjects = [
            Subject("BACSE205", "Fundamentals of AI & ML", 4, 4, 55, days_to_exam=2),
            Subject("BCSE302L", "Database Management Systems", 3, 3, 80, days_to_exam=14),
        ]
        res = self.agent.generate_timetable(subjects, daily_hours=3, preferred_window="Morning", days=2)
        top_code = res["ranked"][0][1].code
        self.assertEqual(top_code, "BACSE205")
        self.assertEqual(sum(res["allocations"].values()), 6)
        self.assertEqual(res["coverage_pct"], 100.0)

    def test_constrained_budget_respects_slot_limit(self) -> None:
        subjects = [
            Subject("BACSE205", "Fundamentals of AI & ML", 4, 4, 30, days_to_exam=2),
            Subject("BCSE202L", "DSA", 4, 4, 60, days_to_exam=8),
            Subject("BCSE302L", "DBMS", 3, 3, 75, days_to_exam=12),
        ]
        res = self.agent.generate_timetable(subjects, daily_hours=1, preferred_window="Afternoon", days=2)
        self.assertEqual(res["total_slots"], 2)
        self.assertEqual(sum(res["allocations"].values()), 2)


class TestSmartCampusAgent(unittest.TestCase):
    def setUp(self) -> None:
        self.agent = SmartCampusAgent()

    def test_idle_lab_auto_shutdown_and_library_crowd(self) -> None:
        zones = [
            CampusZone("PRP-104", "Lab", 0, 40, 24.0, 300, class_scheduled=False, devices_currently_on=True),
            CampusZone("Periyar Central Library", "Library", 275, 300, 26.5, 280, class_scheduled=False),
        ]
        report = self.agent.manage_campus(zones, eco_mode=False, time_of_day="Day")
        lab_dec, lib_dec = report["decisions"]
        self.assertTrue(lab_dec["power"].startswith("OFF"))
        self.assertEqual(lab_dec["hvac"], "OFF")
        self.assertIn("HIGH CROWD", lib_dec["crowd_status"])

    def test_eco_mode_raises_cooling_setpoint(self) -> None:
        zones = [CampusZone("TT-202", "Classroom", 35, 60, 27.5, 400, class_scheduled=True)]
        report = self.agent.manage_campus(zones, eco_mode=True, time_of_day="Day")
        self.assertIn("ECO", report["decisions"][0]["hvac"])


class TestAITutoringAgent(unittest.TestCase):
    def setUp(self) -> None:
        self.agent = AITutoringAgent()

    def test_level_classification_and_correct_practice(self) -> None:
        res_basic = self.agent.tutor_session("Fundamentals of AI & ML", 2, 5, student_practice_choice=1)
        self.assertEqual(res_basic["assigned_level"], "Basic")
        self.assertTrue(res_basic["practice_passed"])

        res_adv = self.agent.tutor_session("Database Management Systems", 5, 5, student_practice_choice=1)
        self.assertEqual(res_adv["assigned_level"], "Advanced")
        self.assertTrue(res_adv["practice_passed"])

    def test_incorrect_practice_triggers_review(self) -> None:
        res_int = self.agent.tutor_session("Data Structures & Algorithms", 3, 5, student_practice_choice=0)
        self.assertEqual(res_int["assigned_level"], "Intermediate")
        self.assertFalse(res_int["practice_passed"])
        self.assertIn("Review the hint", res_int["recommendation"])


if __name__ == "__main__":
    unittest.main()
