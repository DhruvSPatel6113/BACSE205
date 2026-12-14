import sys
from assistant.agents import campus, timetable, tutor
from assistant.ui import BOLD, CYAN, GREEN, REG_NO, RESET, print_panel


def run_all() -> None:
    print(f"\n>>> Starting VIT Campus Personal AI Assistant | Reg No: {REG_NO} <<<")
    timetable.run_tests()
    campus.run_tests()
    tutor.run_tests()
    print(f"\n>>> All applications & test cases completed for Reg No: {REG_NO} <<<\n")


def interactive_menu() -> None:
    while True:
        print_panel(
            f"VIT Campus Personal AI Assistant (Reg No: {REG_NO})",
            [
                f"{BOLD}1.{RESET} Run App 1: Study Timetable Recommendation AI Agent (3 Test Cases)",
                f"{BOLD}2.{RESET} Run App 2: Smart Campus Management AI Agent (3 Test Cases)",
                f"{BOLD}3.{RESET} Run App 3: Adaptive AI Tutoring Agent (3 Test Cases)",
                f"{BOLD}4.{RESET} Run {GREEN}ALL{RESET} Applications & Test Cases",
                f"{BOLD}0.{RESET} Exit",
            ],
            color=CYAN,
        )
        choice = input("Select an option [0-4]: ").strip()
        if choice == "1":
            timetable.run_tests()
        elif choice == "2":
            campus.run_tests()
        elif choice == "3":
            tutor.run_tests()
        elif choice == "4":
            run_all()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 0-4.")


if __name__ == "__main__":
    if "--all" in sys.argv:
        run_all()
    else:
        interactive_menu()
