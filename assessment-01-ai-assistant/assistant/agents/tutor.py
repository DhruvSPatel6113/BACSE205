from assistant.models import PracticeQuestion
from assistant.ui import (
    BOLD, CYAN, GREEN, MAGENTA, RED, RESET, YELLOW,
    print_header, print_panel,
)

CURRICULUM: dict[str, dict[str, dict]] = {
    "Fundamentals of AI & ML": {
        "Basic": {
            "topic": "AI vs. Machine Learning vs. Rule-Based Systems",
            "lesson": (
                "Rule-based systems follow explicit human-written IF-THEN rules. "
                "Machine Learning (ML) learns patterns from data without explicit rules. "
                "Artificial Intelligence (AI) is the broader field encompassing both."
            ),
            "roadmap": [
                "Understand Intelligent Agents and PEAS (Performance, Environment, Actuators, Sensors)",
                "Distinguish deterministic rules from data-driven ML models",
                "Build a simple reflex agent in Python",
            ],
            "question": PracticeQuestion(
                prompt="Which approach learns decision boundaries automatically from labeled training data?",
                options=["Hardcoded IF-ELSE rules", "Supervised Machine Learning", "Static lookup table", "Manual flowchart"],
                correct_index=1,
                hint="Think about which method improves from examples rather than fixed rules.",
                explanation="Supervised ML infers patterns from labeled (input, output) examples.",
            ),
        },
        "Intermediate": {
            "topic": "Heuristic Search (A*) & Supervised Evaluation Metrics",
            "lesson": (
                "A* search combines path cost g(n) and admissible heuristic h(n) as f(n) = g(n) + h(n) "
                "to guarantee optimal paths. In ML classification, accuracy alone can mislead on imbalanced "
                "data, so precision, recall, and F1-score are used."
            ),
            "roadmap": [
                "Compare BFS, DFS, Greedy Best-First, and A* search",
                "Implement train/test split and cross-validation",
                "Evaluate classifiers using confusion matrix & F1-score",
            ],
            "question": PracticeQuestion(
                prompt="For A* search to guarantee an optimal path, the heuristic h(n) must be:",
                options=["Always zero", "Admissible (never overestimates true cost)", "Greater than g(n)", "Randomly sampled"],
                correct_index=1,
                hint="What property prevents A* from skipping the true shortest path?",
                explanation="An admissible heuristic never overestimates the true remaining cost to the goal.",
            ),
        },
        "Advanced": {
            "topic": "Markov Decision Processes (MDPs) & Bias-Variance Tradeoff",
            "lesson": (
                "MDPs formalize sequential decision-making under uncertainty via (S, A, P, R, gamma) "
                "and Bellman optimality equations. Meanwhile, high-capacity models risk high variance "
                "(overfitting), mitigated via regularization (L1/L2) and ensemble methods."
            ),
            "roadmap": [
                "Derive Value Iteration and Policy Iteration updates",
                "Analyze bias-variance decomposition across model families",
                "Design reinforcement learning reward shaping safely",
            ],
            "question": PracticeQuestion(
                prompt="In an MDP, increasing the discount factor gamma toward 1.0 causes the agent to:",
                options=[
                    "Ignore all future rewards",
                    "Value long-term future rewards more strongly",
                    "Take purely random actions",
                    "Eliminate state transitions",
                ],
                correct_index=1,
                hint="gamma multiplies future rewards (gamma^t * R_t).",
                explanation="A gamma closer to 1 gives higher weight to long-term cumulative rewards.",
            ),
        },
    },
    "Data Structures & Algorithms": {
        "Basic": {
            "topic": "Arrays, Stacks, Queues & Big-O Notation",
            "lesson": (
                "Arrays allow O(1) random access by index. Stacks follow LIFO (push/pop in O(1)), "
                "while Queues follow FIFO (enqueue/dequeue in O(1)). Big-O measures worst-case growth."
            ),
            "roadmap": [
                "Master time & space complexity of loops and recursion",
                "Implement Stack and Queue using arrays/linked lists",
                "Solve basic two-pointer and sliding-window problems",
            ],
            "question": PracticeQuestion(
                prompt="What is the worst-case time complexity of accessing an element by index in an array?",
                options=["O(n)", "O(log n)", "O(1)", "O(n^2)"],
                correct_index=2,
                hint="Array elements sit in contiguous memory.",
                explanation="Contiguous memory allows direct address calculation in constant O(1) time.",
            ),
        },
        "Intermediate": {
            "topic": "Trees, Heaps & Graph Traversals (BFS/DFS)",
            "lesson": (
                "Binary Search Trees support O(h) search, while balanced trees (AVL/Red-Black) keep h = O(log n). "
                "BFS uses a queue for shortest unweighted paths; DFS uses recursion/stack for topological sort."
            ),
            "roadmap": [
                "Implement BFS and DFS on adjacency lists",
                "Use min-heaps / priority queues for Top-K and Dijkstra",
                "Practice tree traversals (inorder, preorder, level-order)",
            ],
            "question": PracticeQuestion(
                prompt="Which traversal of a Binary Search Tree yields keys in sorted ascending order?",
                options=["Preorder", "Inorder", "Postorder", "Level-order"],
                correct_index=1,
                hint="Visit Left subtree, then Root, then Right subtree.",
                explanation="Inorder traversal visits Left -> Root -> Right, producing sorted order in a BST.",
            ),
        },
        "Advanced": {
            "topic": "Dynamic Programming & Amortized Analysis",
            "lesson": (
                "Dynamic Programming solves problems with overlapping subproblems and optimal substructure "
                "via memoization or bottom-up tabulation. Amortized analysis (e.g., potential method) proves "
                "average cost per operation over a sequence, such as O(1) amortized append in dynamic arrays."
            ),
            "roadmap": [
                "Formulate state transitions for Knapsack, LCS, and Edit Distance",
                "Optimize DP space from O(n^2) to O(n)",
                "Apply Union-Find with path compression & rank",
            ],
            "question": PracticeQuestion(
                prompt="Which two properties must a problem satisfy to be solved effectively with Dynamic Programming?",
                options=[
                    "Greedy choice & sorting",
                    "Optimal substructure & overlapping subproblems",
                    "Constant space & linear input",
                    "Bipartite graph & DAG",
                ],
                correct_index=1,
                hint="Think about reusing solutions to smaller subproblems.",
                explanation="DP relies on optimal substructure and overlapping subproblems.",
            ),
        },
    },
    "Database Management Systems": {
        "Basic": {
            "topic": "Relational Model, Keys & Basic SQL Queries",
            "lesson": (
                "Tables (relations) store tuples (rows) with attributes (columns). A Primary Key uniquely "
                "identifies each row, while a Foreign Key enforces referential integrity across tables."
            ),
            "roadmap": [
                "Write SELECT, WHERE, GROUP BY, and JOIN queries",
                "Understand Primary, Candidate, and Foreign keys",
                "Convert ER diagrams into relational schemas",
            ],
            "question": PracticeQuestion(
                prompt="Which SQL clause is used to filter grouped rows after aggregation (e.g., COUNT)?",
                options=["WHERE", "HAVING", "ORDER BY", "DISTINCT"],
                correct_index=1,
                hint="WHERE filters rows before grouping; another clause filters after GROUP BY.",
                explanation="HAVING filters groups produced by GROUP BY based on aggregate conditions.",
            ),
        },
        "Intermediate": {
            "topic": "Normalization (1NF-BCNF) & Indexing",
            "lesson": (
                "Normalization eliminates update, insertion, and deletion anomalies by decomposing relations "
                "using functional dependencies (1NF, 2NF, 3NF, BCNF). Indexes speed up reads at a small write cost."
            ),
            "roadmap": [
                "Compute attribute closures and candidate keys",
                "Decompose tables to 3NF and BCNF without losing joins",
                "Compare clustered vs. non-clustered indexes",
            ],
            "question": PracticeQuestion(
                prompt="A relation in 2NF is in 3NF if it has no:",
                options=["Primary keys", "Transitive dependencies of non-prime attributes", "Foreign keys", "Composite keys"],
                correct_index=1,
                hint="3NF removes dependencies like A -> B -> C where B is non-prime.",
                explanation="3NF eliminates transitive dependencies of non-prime attributes on candidate keys.",
            ),
        },
        "Advanced": {
            "topic": "B+ Trees, ACID Transactions & Concurrency Control",
            "lesson": (
                "B+ Trees keep all data pointers in linked leaf nodes for fast range scans. Two-Phase Locking "
                "(2PL) ensures conflict serializability, while MVCC avoids reader-writer blocking."
            ),
            "roadmap": [
                "Test schedules for conflict serializability using precedence graphs",
                "Analyze Strict 2PL vs. Timestamp Ordering & Deadlock detection",
                "Understand Write-Ahead Logging (WAL) and ARIES recovery",
            ],
            "question": PracticeQuestion(
                prompt="Why do databases prefer B+ Trees over standard Binary Search Trees for disk-based indexing?",
                options=[
                    "B+ Trees do not require balancing",
                    "High fan-out reduces tree height and disk I/O, and linked leaves speed up range queries",
                    "B+ Trees only work in RAM",
                    "B+ Trees allow duplicate primary keys",
                ],
                correct_index=1,
                hint="Disk reads happen in pages/blocks, so fewer tree levels mean fewer disk seeks.",
                explanation="B+ Trees pack many keys per node (high fan-out) and link leaves sequentially.",
            ),
        },
    },
}


class AITutoringAgent:
    def classify_level(self, diagnostic_score_pct: float) -> str:
        if diagnostic_score_pct < 45.0:
            return "Basic"
        if diagnostic_score_pct < 75.0:
            return "Intermediate"
        return "Advanced"

    def tutor_session(
        self,
        subject: str,
        correct_answers: int,
        total_questions: int,
        student_practice_choice: int,
    ) -> dict:
        if subject not in CURRICULUM:
            raise ValueError(f"Unsupported subject: {subject}")

        score_pct = round((correct_answers / max(total_questions, 1)) * 100.0, 1)
        level = self.classify_level(score_pct)
        module = CURRICULUM[subject][level]
        q: PracticeQuestion = module["question"]

        is_correct = student_practice_choice == q.correct_index
        next_step = (
            f"Great job! You are ready to progress toward the next milestone in {level} ({subject})."
            if is_correct
            else f"Review the hint: '{q.hint}' and revisit '{module['topic']}' before advancing."
        )

        return {
            "subject": subject,
            "diagnostic_score": f"{correct_answers}/{total_questions} ({score_pct}%)",
            "assigned_level": level,
            "topic": module["topic"],
            "lesson": module["lesson"],
            "roadmap": module["roadmap"],
            "practice_prompt": q.prompt,
            "options": q.options,
            "student_choice": q.options[student_practice_choice],
            "correct_answer": q.options[q.correct_index],
            "practice_passed": is_correct,
            "explanation": q.explanation,
            "recommendation": next_step,
        }


def display_tutor_session(res: dict) -> None:
    level_color = (
        RED if res["assigned_level"] == "Basic"
        else (YELLOW if res["assigned_level"] == "Intermediate" else GREEN)
    )
    print_panel(
        "Learner Diagnostic Profile",
        [
            f"Subject          : {BOLD}{res['subject']}{RESET}",
            f"Diagnostic Score : {res['diagnostic_score']}   |   Assigned Level : {BOLD}{level_color}{res['assigned_level'].upper()}{RESET}",
            f"Current Topic    : {CYAN}{res['topic']}{RESET}",
        ],
    )

    print_panel("Adaptive Lesson", [res["lesson"]], color=CYAN)

    roadmap_lines = [f"{idx}. {step}" for idx, step in enumerate(res["roadmap"], start=1)]
    print_panel("Personalized Learning Roadmap", roadmap_lines, color=MAGENTA)

    status_badge = f"{GREEN}[PASS] CORRECT{RESET}" if res["practice_passed"] else f"{RED}[REVIEW] NEEDS REVIEW{RESET}"
    practice_lines = [
        f"Q: {BOLD}{res['practice_prompt']}{RESET}",
        *[f"   {idx + 1}) {opt}" for idx, opt in enumerate(res["options"])],
        "",
        f"Student Answer  : {res['student_choice']}  ->  {status_badge}",
        f"Expected Answer : {res['correct_answer']}",
        f"Explanation     : {res['explanation']}",
        f"Next Step       : {res['recommendation']}",
    ]
    print_panel("Practice Check & Feedback", practice_lines, color=GREEN if res["practice_passed"] else YELLOW)


def run_tests() -> None:
    agent = AITutoringAgent()

    print_header("App 3: Adaptive AI Tutoring Agent", "TC1 - Basic Level (Fundamentals of AI & ML, 2/5 Diagnostic)")
    display_tutor_session(agent.tutor_session("Fundamentals of AI & ML", 2, 5, 1))

    print_header("App 3: Adaptive AI Tutoring Agent", "TC2 - Intermediate Level (DSA, 3/5 Diagnostic)")
    display_tutor_session(agent.tutor_session("Data Structures & Algorithms", 3, 5, 0))

    print_header("App 3: Adaptive AI Tutoring Agent", "TC3 - Advanced Level (DBMS, 5/5 Diagnostic)")
    display_tutor_session(agent.tutor_session("Database Management Systems", 5, 5, 1))


if __name__ == "__main__":
    run_tests()
