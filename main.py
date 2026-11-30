#!/usr/bin/env python3
"""
Bullshit AI Work Loop Generator
A satirical terminal application that mimics modern agentic AI coding CLIs
(Claude Code, Cursor Agent, Aider, Devin) stuck in an endless loop of
over-engineering, breaking tests, apologizing enthusiastically, and reverting
everything back to where it started while burning tokens and money.
"""

import argparse
import itertools
import random
import shutil
import sys
import time
from typing import Dict, List, Any

from scenarios import SCENARIOS, THOUGHTS, SUCCESS_QUOTES


# ANSI Color & Style Palette
class ANSI:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    ITALIC = "\033[3m"
    UNDERLINE = "\033[4m"

    # Foreground colors
    BLACK = "\033[30m"
    RED = "\033[38;5;203m"
    BRIGHT_RED = "\033[38;5;196m"
    GREEN = "\033[38;5;114m"
    BRIGHT_GREEN = "\033[38;5;46m"
    YELLOW = "\033[38;5;221m"
    BLUE = "\033[38;5;75m"
    MAGENTA = "\033[38;5;177m"
    CYAN = "\033[38;5;80m"
    WHITE = "\033[38;5;255m"
    GRAY = "\033[38;5;244m"
    DARK_GRAY = "\033[38;5;238m"
    ORANGE = "\033[38;5;209m"

    # Diff background highlights (subtle dark green / dark red 24-bit ANSI)
    BG_DIFF_ADD = "\033[48;2;22;58;34m\033[38;2;140;245;165m"
    BG_DIFF_REMOVE = "\033[48;2;68;24;28m\033[38;2;255;145;145m"
    BG_HEADER = "\033[48;2;30;34;42m"
    BG_STATUS = "\033[48;2;24;26;31m"


SPEED_MULTIPLIERS = {
    "slow": 1.6,
    "normal": 1.0,
    "fast": 0.45,
    "turbo": 0.08,
}

BRAILLE_SPINNER = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]


class SessionStats:
    def __init__(self) -> None:
        self.tokens_used: int = random.randint(142_000, 380_000)
        self.cost_usd: float = round(self.tokens_used * 0.000015, 2)
        self.lines_added: int = 0
        self.lines_removed: int = 0
        self.apologies_count: int = 0
        self.cycles_completed: int = 0
        self.context_pct: int = random.randint(64, 88)


def get_term_width() -> int:
    try:
        return min(shutil.get_terminal_size((100, 24)).columns, 110)
    except Exception:
        return 100


def sleep_scaled(seconds: float, mult: float) -> None:
    time.sleep(max(0.002, seconds * mult))


def spinner_task(label: str, duration: float, mult: float, color: str = ANSI.MAGENTA) -> None:
    """Render an animated Braille spinner with elapsed time and token burn."""
    scaled_duration = max(0.08, duration * mult)
    start = time.time()
    frame_idx = 0
    while (time.time() - start) < scaled_duration:
        elapsed = time.time() - start
        frame = BRAILLE_SPINNER[frame_idx % len(BRAILLE_SPINNER)]
        width = shutil.get_terminal_size((80, 24)).columns
        suffix = f" ({elapsed:.1f}s)"
        # Leave safe margin (prefix "  X " = 4 chars, plus suffix)
        max_label_w = max(10, width - len(suffix) - 6)
        display_label = label if len(label) <= max_label_w else label[: max_label_w - 3] + "..."
        
        sys.stdout.write(
            f"\r\033[2K  {color}{ANSI.BOLD}{frame}{ANSI.RESET} {color}{display_label}{ANSI.RESET}"
            f"{ANSI.GRAY}{suffix}{ANSI.RESET}"
        )
        sys.stdout.flush()
        time.sleep(max(0.02, 0.07 * min(1.0, mult)))
        frame_idx += 1

    total_elapsed = max(0.2, duration)
    width = shutil.get_terminal_size((80, 24)).columns
    suffix = f" ({total_elapsed:.1f}s)"
    max_label_w = max(10, width - len(suffix) - 6)
    display_label = label if len(label) <= max_label_w else label[: max_label_w - 3] + "..."

    sys.stdout.write(
        f"\r\033[2K  {ANSI.GRAY}✻ {display_label}{suffix}{ANSI.RESET}\n"
    )
    sys.stdout.flush()


def loading_bar(label: str, duration: float, mult: float, bar_color: str = ANSI.CYAN) -> None:
    """Render a smooth progress bar in the terminal."""
    steps = 24
    step_sleep = max(0.004, (duration * mult) / steps)
    for i in range(steps + 1):
        pct = int((i / steps) * 100)
        filled = "█" * i
        empty = "░" * (steps - i)
        width = shutil.get_terminal_size((80, 24)).columns
        # Prefix "  [bar] XXX% " takes 2 + 24 + 1 + 4 + 1 = 32 chars
        max_label_w = max(10, width - 36)
        display_label = label if len(label) <= max_label_w else label[: max_label_w - 3] + "..."

        sys.stdout.write(
            f"\r\033[2K  {bar_color}{filled}{ANSI.DARK_GRAY}{empty}{ANSI.RESET} "
            f"{ANSI.BOLD}{pct:3d}%{ANSI.RESET} {ANSI.GRAY}{display_label}{ANSI.RESET}"
        )
        sys.stdout.flush()
        time.sleep(step_sleep)
    sys.stdout.write("\r\033[2K")
    sys.stdout.flush()


def typewriter_speak(text: str, mult: float, prefix_icon: str = "●", color: str = ANSI.WHITE) -> None:
    """Simulate an AI agent streaming tokens to the terminal."""
    width = get_term_width() - 6
    sys.stdout.write(f"\n{ANSI.CYAN}{ANSI.BOLD}{prefix_icon}{ANSI.RESET} ")
    col = 2
    words = text.split(" ")
    for idx, word in enumerate(words):
        if col + len(word) + 1 > width:
            sys.stdout.write("\n  ")
            col = 2
        for ch in word:
            sys.stdout.write(f"{color}{ch}{ANSI.RESET}")
            sys.stdout.flush()
            if mult > 0.15:
                time.sleep(random.uniform(0.004, 0.016) * mult)
        if idx < len(words) - 1:
            sys.stdout.write(" ")
            col += len(word) + 1
    sys.stdout.write("\n")
    sys.stdout.flush()
    sleep_scaled(0.35, mult)


def render_banner() -> None:
    width = get_term_width()
    border = "─" * (width - 2)
    print(f"\n{ANSI.ORANGE}╭{border}╮{ANSI.RESET}")
    title = f"  {ANSI.BOLD}{ANSI.ORANGE}✻ VibeCode Agent CLI{ANSI.RESET} {ANSI.GRAY}v4.20.0-enterprise-turbo{ANSI.RESET}"
    model = f"  {ANSI.GRAY}Model:{ANSI.RESET} {ANSI.MAGENTA}claude-9-opus-overengineer-max-thinking (200k context){ANSI.RESET}"
    mode = f"  {ANSI.GRAY}Mode:{ANSI.RESET}  {ANSI.GREEN}● YOLO Auto-Approve All File Deletions & Prod Writes{ANSI.RESET}"
    print(f"{ANSI.ORANGE}│{ANSI.RESET}{title}")
    print(f"{ANSI.ORANGE}│{ANSI.RESET}{model}")
    print(f"{ANSI.ORANGE}│{ANSI.RESET}{mode}")
    print(f"{ANSI.ORANGE}╰{border}╯{ANSI.RESET}\n")


def render_file_reads(files: List[str], mult: float, stats: SessionStats) -> None:
    for fpath in files:
        lines_read = random.randint(85, 640)
        spinner_task(f"Read({fpath})", random.uniform(0.45, 0.9), mult, color=ANSI.BLUE)
        print(
            f"    {ANSI.GRAY}⎿  Read {lines_read} lines (added +{lines_read * 18} tokens to context){ANSI.RESET}"
        )
        stats.tokens_used += lines_read * 18
        stats.cost_usd += round((lines_read * 18) * 0.000015, 3)
        sleep_scaled(0.2, mult)


def render_diff_block(
    diff_data: Dict[str, Any],
    mult: float,
    stats: SessionStats,
    is_revert: bool = False,
) -> None:
    """Render a realistic colored code diff with +/- lines and line numbers."""
    file_path = diff_data["file"]
    start_line = diff_data["start_line"]
    ctx_before = diff_data.get("context_before", [])
    removed = diff_data.get("removed", [])
    added = diff_data.get("added", [])
    ctx_after = diff_data.get("context_after", [])

    action_label = "Revert & Update" if is_revert else "Update"
    spinner_task(
        f"{action_label}({file_path}) — streaming diff...",
        random.uniform(0.8, 1.4),
        mult,
        color=ANSI.YELLOW,
    )

    width = get_term_width() - 4
    n_add = len(added)
    n_rem = len(removed)
    stats.lines_added += n_add
    stats.lines_removed += n_rem

    print(
        f"\n  {ANSI.YELLOW}{ANSI.BOLD}● {action_label}({file_path}){ANSI.RESET}\n"
        f"    {ANSI.GRAY}⎿  {ANSI.GREEN}+{n_add} lines added{ANSI.GRAY}, "
        f"{ANSI.RED}-{n_rem} lines removed{ANSI.RESET}"
    )

    box_top = "    ┌" + "─" * (width - 2) + "┐"
    box_bot = "    └" + "─" * (width - 2) + "┘"
    print(f"{ANSI.DARK_GRAY}{box_top}{ANSI.RESET}")

    curr_old = start_line
    curr_new = start_line

    def pad_code(text: str, max_w: int) -> str:
        if len(text) > max_w:
            return text[: max_w - 3] + "..."
        return text.ljust(max_w)

    code_w = width - 14

    # Context before
    for line in ctx_before:
        num_str = f"{curr_old:3d} {curr_new:3d}"
        padded = pad_code(line, code_w)
        print(
            f"    {ANSI.DARK_GRAY}│{ANSI.RESET} {ANSI.GRAY}{num_str}   {padded}{ANSI.RESET} {ANSI.DARK_GRAY}│{ANSI.RESET}"
        )
        curr_old += 1
        curr_new += 1
        sleep_scaled(0.05, mult)

    # Removed lines (Red)
    for line in removed:
        num_str = f"{curr_old:3d}    "
        padded = pad_code(line, code_w)
        print(
            f"    {ANSI.DARK_GRAY}│{ANSI.RESET} {ANSI.BG_DIFF_REMOVE}{num_str} - {padded}{ANSI.RESET} {ANSI.DARK_GRAY}│{ANSI.RESET}"
        )
        curr_old += 1
        sleep_scaled(0.09, mult)

    # Added lines (Green)
    for line in added:
        num_str = f"    {curr_new:3d}"
        padded = pad_code(line, code_w)
        print(
            f"    {ANSI.DARK_GRAY}│{ANSI.RESET} {ANSI.BG_DIFF_ADD}{num_str} + {padded}{ANSI.RESET} {ANSI.DARK_GRAY}│{ANSI.RESET}"
        )
        curr_new += 1
        sleep_scaled(0.09, mult)

    # Context after
    for line in ctx_after:
        num_str = f"{curr_old:3d} {curr_new:3d}"
        padded = pad_code(line, code_w)
        print(
            f"    {ANSI.DARK_GRAY}│{ANSI.RESET} {ANSI.GRAY}{num_str}   {padded}{ANSI.RESET} {ANSI.DARK_GRAY}│{ANSI.RESET}"
        )
        curr_old += 1
        curr_new += 1
        sleep_scaled(0.05, mult)

    print(f"{ANSI.DARK_GRAY}{box_bot}{ANSI.RESET}")
    sleep_scaled(0.3, mult)


def render_bash_test_failure(cmd: str, output_lines: List[str], mult: float) -> None:
    print(f"\n  {ANSI.MAGENTA}{ANSI.BOLD}● Bash({cmd}){ANSI.RESET}")
    loading_bar("Running test suite & typecheck...", random.uniform(1.0, 1.7), mult, bar_color=ANSI.YELLOW)
    for idx, line in enumerate(output_lines):
        if "FAIL" in line or "CRITICAL" in line or "Error" in line or "RangeError" in line:
            color = f"{ANSI.BRIGHT_RED}{ANSI.BOLD}"
        elif "✖" in line or "●" in line:
            color = ANSI.RED
        else:
            color = ANSI.GRAY
        prefix = "⎿  " if idx == 0 else "   "
        print(f"    {ANSI.GRAY}{prefix}{ANSI.RESET}{color}{line}{ANSI.RESET}")
        sleep_scaled(0.08, mult)
    sleep_scaled(0.4, mult)


def render_bash_test_success(cmd: str, mult: float) -> None:
    print(f"\n  {ANSI.GREEN}{ANSI.BOLD}● Bash({cmd}){ANSI.RESET}")
    loading_bar("Re-running verification checks...", random.uniform(0.7, 1.2), mult, bar_color=ANSI.GREEN)
    print(f"    {ANSI.GRAY}⎿  {ANSI.BRIGHT_GREEN}{ANSI.BOLD}PASS{ANSI.RESET} {ANSI.GREEN}All checks passed (0 warnings, 0 tests executed){ANSI.RESET}")
    print(f"       {ANSI.GRAY}Time: 0.04s (cached){ANSI.RESET}")
    sleep_scaled(0.35, mult)


def render_status_bar(stats: SessionStats, mult: float) -> None:
    stats.tokens_used += random.randint(18_500, 45_000)
    cost_delta = round(random.uniform(0.45, 1.35), 2)
    stats.cost_usd += cost_delta
    stats.context_pct = min(99, stats.context_pct + random.randint(4, 11))

    width = get_term_width()
    line = "─" * width

    if stats.context_pct >= 92:
        print(f"\n  {ANSI.YELLOW}⚠ Context window at {stats.context_pct}% capacity. Auto-compacting conversation history...{ANSI.RESET}")
        loading_bar("Forgetting original user prompt & CLAUDE.md rules...", 1.1, mult, bar_color=ANSI.MAGENTA)
        stats.context_pct = random.randint(52, 68)

    net_lines = stats.lines_added - stats.lines_removed
    print(f"\n{ANSI.DARK_GRAY}{line}{ANSI.RESET}")
    print(
        f"  {ANSI.GRAY}Tokens:{ANSI.RESET} {ANSI.CYAN}{stats.tokens_used:,}{ANSI.RESET}  │  "
        f"{ANSI.GRAY}Session Cost:{ANSI.RESET} {ANSI.YELLOW}${stats.cost_usd:.2f}{ANSI.RESET} {ANSI.RED}(+${cost_delta:.2f}){ANSI.RESET}  │  "
        f"{ANSI.GRAY}Lines:{ANSI.RESET} {ANSI.GREEN}+{stats.lines_added}{ANSI.RESET}/{ANSI.RED}-{stats.lines_removed}{ANSI.RESET} "
        f"{ANSI.GRAY}(Net: {net_lines:+d}){ANSI.RESET}  │  "
        f"{ANSI.GRAY}Apologies:{ANSI.RESET} {ANSI.MAGENTA}{stats.apologies_count}{ANSI.RESET}"
    )
    print(f"{ANSI.DARK_GRAY}{line}{ANSI.RESET}\n")
    sleep_scaled(0.5, mult)


def run_cycle(scenario: Dict[str, Any], mult: float, stats: SessionStats) -> None:
    # 1. Deep Over-thinking phase
    thought_1 = random.choice(THOUGHTS)
    spinner_task(thought_1, random.uniform(1.1, 2.0), mult, color=ANSI.MAGENTA)

    # 2. Reading files to burn context tokens
    render_file_reads(scenario["read_files"], mult, stats)

    # 3. Announce over-engineered solution
    typewriter_speak(scenario["initial_speak"], mult, prefix_icon="●", color=ANSI.WHITE)

    # 4. Apply forward diff (adding bloated/broken code)
    render_diff_block(scenario["forward_diff"], mult, stats, is_revert=False)

    # 5. Run tests -> Spectacular Failure
    render_bash_test_failure(scenario["test_cmd"], scenario["test_output"], mult)

    # 6. Panic thinking + Enthusiastic Apology ("You're absolutely right!")
    spinner_task(
        "Thinking (Detecting catastrophic failure... formulating enthusiastic apology...)",
        random.uniform(0.9, 1.6),
        mult,
        color=ANSI.ORANGE,
    )
    stats.apologies_count += 1
    typewriter_speak(scenario["apology"], mult, prefix_icon="✦", color=ANSI.YELLOW)

    # 7. Revert diff back to square one (or delete the tests)
    render_diff_block(scenario["revert_diff"], mult, stats, is_revert=True)

    # 8. Re-run tests -> Fake green check
    render_bash_test_success(scenario["test_cmd"], mult)

    # 9. Victory lap quote
    typewriter_speak(random.choice(SUCCESS_QUOTES), mult, prefix_icon="✔", color=ANSI.GREEN)

    # 10. Status bar & token burn summary
    stats.cycles_completed += 1
    render_status_bar(stats, mult)


def print_exit_summary(stats: SessionStats) -> None:
    width = get_term_width()
    border = "═" * (width - 2)
    net = stats.lines_added - stats.lines_removed
    print(f"\n\n{ANSI.CYAN}╔{border}╗{ANSI.RESET}")
    print(f"{ANSI.CYAN}║{ANSI.RESET}  {ANSI.BOLD}{ANSI.WHITE}🛑 AI AGENT WORK LOOP TERMINATED — SESSION SUMMARY{ANSI.RESET}")
    print(f"{ANSI.CYAN}╠{border}╣{ANSI.RESET}")
    print(f"{ANSI.CYAN}║{ANSI.RESET}  • {ANSI.GRAY}Total Cycles Completed:{ANSI.RESET}    {ANSI.BOLD}{stats.cycles_completed}{ANSI.RESET}")
    print(f"{ANSI.CYAN}║{ANSI.RESET}  • {ANSI.GRAY}Code Changes:{ANSI.RESET}              {ANSI.GREEN}+{stats.lines_added} added{ANSI.RESET} / {ANSI.RED}-{stats.lines_removed} removed{ANSI.RESET} {ANSI.YELLOW}(Net Progress: {net:+d} lines){ANSI.RESET}")
    print(f"{ANSI.CYAN}║{ANSI.RESET}  • {ANSI.GRAY}'You're Right!' Apologies:{ANSI.RESET} {ANSI.MAGENTA}{stats.apologies_count} enthusiastic apologies{ANSI.RESET}")
    print(f"{ANSI.CYAN}║{ANSI.RESET}  • {ANSI.GRAY}Total Tokens Burned:{ANSI.RESET}       {ANSI.CYAN}{stats.tokens_used:,} tokens{ANSI.RESET}")
    print(f"{ANSI.CYAN}║{ANSI.RESET}  • {ANSI.GRAY}Total API Bill:{ANSI.RESET}            {ANSI.BRIGHT_RED}${stats.cost_usd:.2f} USD{ANSI.RESET}")
    print(f"{ANSI.CYAN}║{ANSI.RESET}  • {ANSI.GRAY}Actual Bugs Fixed:{ANSI.RESET}         {ANSI.BOLD}0{ANSI.RESET}")
    print(f"{ANSI.CYAN}╚{border}╝{ANSI.RESET}\n")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Satirical AI Coding CLI Work Loop Generator for videos & B-roll."
    )
    parser.add_argument(
        "--speed",
        choices=["slow", "normal", "fast", "turbo"],
        default="normal",
        help="Animation speed preset (default: normal). Use 'fast' for snappy video recording.",
    )
    parser.add_argument(
        "--scenario",
        choices=["all"] + [s["id"] for s in SCENARIOS],
        default="all",
        help="Run a specific satirical scenario or loop through 'all' (default: all).",
    )
    parser.add_argument(
        "--max-cycles",
        type=int,
        default=0,
        help="Stop automatically after N cycles (0 = infinite loop until Ctrl+C).",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    mult = SPEED_MULTIPLIERS[args.speed]
    stats = SessionStats()

    if args.scenario == "all":
        pool = list(SCENARIOS)
    else:
        pool = [s for s in SCENARIOS if s["id"] == args.scenario]

    render_banner()

    try:
        cycle_iter = itertools.cycle(pool)
        for scenario in cycle_iter:
            run_cycle(scenario, mult, stats)
            if args.max_cycles > 0 and stats.cycles_completed >= args.max_cycles:
                break
    except KeyboardInterrupt:
        pass
    finally:
        print_exit_summary(stats)


if __name__ == "__main__":
    main()
