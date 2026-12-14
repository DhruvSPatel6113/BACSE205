import os
import re
import textwrap

REG_NO = "25BCE0859"
INSTITUTION = "VIT Vellore - School of Computer Science and Engineering"
COURSE = "BACSE205 - Fundamentals of AI and ML Lab (Assessment 1)"

if os.name == "nt":
    os.system("")

RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
CYAN = "\033[96m"
BLUE = "\033[94m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
MAGENTA = "\033[95m"

BOX_WIDTH = 84


def _visible_len(text: str) -> int:
    return len(re.sub(r"\033\[[0-9;]*m", "", text))


def _pad(text: str, width: int) -> str:
    return text + (" " * max(0, width - _visible_len(text)))


def progress_bar(pct: float, width: int = 12) -> str:
    clamped = max(0.0, min(100.0, pct))
    filled = round((clamped / 100.0) * width)
    bar = "█" * filled + "░" * (width - filled)
    color = GREEN if clamped >= 70 else (YELLOW if clamped >= 45 else RED)
    return f"{color}{bar}{RESET} {clamped:5.1f}%"


def print_header(app_title: str, test_case_name: str | None = None) -> None:
    inner = BOX_WIDTH - 4
    print(f"\n{CYAN}╔{'═' * (BOX_WIDTH - 2)}╗{RESET}")
    lines = [
        f"{BOLD}{INSTITUTION}{RESET}",
        f"{DIM}{COURSE}{RESET}",
        f"{BOLD}{YELLOW}Registration Number : {REG_NO}{RESET}",
        f"{BOLD}{GREEN}Application         : {app_title}{RESET}",
    ]
    if test_case_name:
        lines.append(f"{MAGENTA}Test Case           : {test_case_name}{RESET}")

    for line in lines:
        print(f"{CYAN}║{RESET} {_pad(line, inner)} {CYAN}║{RESET}")
    print(f"{CYAN}╚{'═' * (BOX_WIDTH - 2)}╝{RESET}")


def print_panel(title: str, body_lines: list[str], color: str = BLUE) -> None:
    inner = BOX_WIDTH - 4
    title_str = f" {BOLD}{title}{RESET}{color} "
    top_dash = max(2, BOX_WIDTH - 3 - _visible_len(title_str))
    print(f"{color}┌─{title_str}{'─' * top_dash}┐{RESET}")

    for raw in body_lines:
        wrapped = textwrap.wrap(raw, width=inner) if raw else [""]
        for line in wrapped:
            print(f"{color}│{RESET} {_pad(line, inner)} {color}│{RESET}")

    print(f"{color}└{'─' * (BOX_WIDTH - 2)}┘{RESET}")


def print_table(headers: list[str], rows: list[list[str]], title: str | None = None) -> None:
    if title:
        print(f"\n  {BOLD}{CYAN}▸ {title}{RESET}")

    widths = [_visible_len(h) for h in headers]
    for row in rows:
        for idx, cell in enumerate(row):
            widths[idx] = max(widths[idx], _visible_len(str(cell)))

    def _sep(left: str, mid: str, right: str) -> str:
        return f"{DIM}{left}" + mid.join("─" * (w + 2) for w in widths) + f"{right}{RESET}"

    print(_sep("┌", "┬", "┐"))
    header_cells = " │ ".join(f"{BOLD}{_pad(h, widths[i])}{RESET}" for i, h in enumerate(headers))
    print(f"{DIM}│{RESET} {header_cells} {DIM}│{RESET}")
    print(_sep("├", "┼", "┤"))

    for row in rows:
        row_cells = " │ ".join(_pad(str(cell), widths[i]) for i, cell in enumerate(row))
        print(f"{DIM}│{RESET} {row_cells} {DIM}│{RESET}")

    print(_sep("└", "┴", "┘"))
