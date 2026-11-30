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
import os
import random
import re
import shutil
import sys
import time
from typing import Dict, List, Any

# Ensure project directory is always in sys.path even when called via symlink or external CWD
PROJECT_DIR = os.path.dirname(os.path.realpath(__file__))
if PROJECT_DIR not in sys.path:
    sys.path.insert(0, PROJECT_DIR)

from scenarios import SCENARIOS as IRONIC_SCENARIOS, THOUGHTS as IRONIC_THOUGHTS, SUCCESS_QUOTES as IRONIC_QUOTES
from serious_scenarios import (
    SERIOUS_SCENARIOS,
    SERIOUS_THOUGHTS,
    SERIOUS_SUCCESS_QUOTES,
)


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


def render_banner(mode: str = "ironic") -> None:
    width = get_term_width()
    border = "─" * (width - 2)
    print(f"\n{ANSI.ORANGE}╭{border}╮{ANSI.RESET}")
    if mode == "serious":
        title = f"  {ANSI.BOLD}{ANSI.CYAN}✻ Enterprise Autonomous Refactor Engine (BS){ANSI.RESET} {ANSI.GRAY}v4.20.0-lts{ANSI.RESET}"
        model = f"  {ANSI.GRAY}Model:{ANSI.RESET} {ANSI.MAGENTA}claude-3-7-sonnet-enterprise-high-reasoning (200k context){ANSI.RESET}"
        mode_str = f"  {ANSI.GRAY}Mode:{ANSI.RESET}  {ANSI.GREEN}● Automated Code Quality Remediation & Contract Verification{ANSI.RESET}"
    else:
        title = f"  {ANSI.BOLD}{ANSI.ORANGE}✻ VibeCode Agent CLI{ANSI.RESET} {ANSI.GRAY}v4.20.0-enterprise-turbo{ANSI.RESET}"
        model = f"  {ANSI.GRAY}Model:{ANSI.RESET} {ANSI.MAGENTA}claude-9-opus-overengineer-max-thinking (200k context){ANSI.RESET}"
        mode_str = f"  {ANSI.GRAY}Mode:{ANSI.RESET}  {ANSI.GREEN}● Auto-Approve All File Deletions & Prod Writes{ANSI.RESET}"
    print(f"{ANSI.ORANGE}│{ANSI.RESET}{title}")
    print(f"{ANSI.ORANGE}│{ANSI.RESET}{model}")
    print(f"{ANSI.ORANGE}│{ANSI.RESET}{mode_str}")
    print(f"{ANSI.ORANGE}╰{border}╯{ANSI.RESET}\n")


def highlight_pattern(text: str, pattern: str) -> str:
    """Highlight matched pattern terms in bold yellow (similar to ripgrep)."""
    try:
        parts = [re.escape(p.strip()) for p in pattern.split("|") if p.strip()]
        if not parts:
            return text
        regex = re.compile(f"({'|'.join(parts)})", re.IGNORECASE)
        return regex.sub(lambda m: f"{ANSI.BOLD}{ANSI.YELLOW}{m.group(0)}{ANSI.RESET}", text)
    except Exception:
        return text


def format_grep_match(fpath: str, line_no: int, content: str, pattern: str, max_w: int) -> str:
    """Format and truncate a single grep match line cleanly."""
    avail_w = max(20, max_w - len(fpath) - len(str(line_no)) - 8)
    if len(content) > avail_w:
        content = content[: avail_w - 3] + "..."
    hl_content = highlight_pattern(content, pattern)
    return (
        f"    {ANSI.BLUE}{fpath}{ANSI.DARK_GRAY}:{ANSI.YELLOW}{line_no}{ANSI.DARK_GRAY}:{ANSI.RESET} {hl_content}"
    )


def render_grep_calls(grep_calls: List[Dict[str, Any]], mult: float, stats: SessionStats) -> None:
    """Render satirical grep/ripgrep searches with matched lines and token consumption."""
    width = get_term_width()
    for grep_data in grep_calls:
        pattern = grep_data.get("pattern", "")
        path = grep_data.get("path", ".")
        matches = grep_data.get("matches", [])
        total_matches = grep_data.get("total_matches", len(matches))
        files_count = grep_data.get("files_count", 1)

        spinner_task(
            f'Grep(pattern="{pattern}", path="{path}")',
            random.uniform(0.45, 0.9),
            mult,
            color=ANSI.CYAN,
        )

        tokens_added = total_matches * 38 + random.randint(320, 940)
        stats.tokens_used += tokens_added
        stats.cost_usd += round(tokens_added * 0.000015, 3)

        for match in matches:
            if isinstance(match, (list, tuple)) and len(match) == 3:
                fpath, line_no, content = match
            elif isinstance(match, dict):
                fpath = match.get("file", "")
                line_no = match.get("line", 0)
                content = match.get("content", "")
            else:
                continue

            print(format_grep_match(fpath, line_no, content, pattern, width))
            sleep_scaled(0.06, mult)

        print(
            f"    {ANSI.GRAY}⎿  Found {total_matches} matches across {files_count} files (added +{tokens_added:,} tokens to context){ANSI.RESET}"
        )
        sleep_scaled(0.2, mult)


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


def render_status_bar(stats: SessionStats, mult: float, mode: str = "ironic") -> None:
    stats.tokens_used += random.randint(18_500, 45_000)
    cost_delta = round(random.uniform(0.45, 1.35), 2)
    stats.cost_usd += cost_delta
    stats.context_pct = min(99, stats.context_pct + random.randint(4, 11))

    width = get_term_width()
    line = "─" * width

    if stats.context_pct >= 92:
        if mode == "serious":
            print(f"\n  {ANSI.CYAN}ℹ Context window threshold at {stats.context_pct}%. Compacting semantic dependency graph...{ANSI.RESET}")
            loading_bar("Pruning intermediate AST cache & symbol indices...", 1.1, mult, bar_color=ANSI.CYAN)
        else:
            print(f"\n  {ANSI.YELLOW}⚠ Context window at {stats.context_pct}% capacity. Auto-compacting conversation history...{ANSI.RESET}")
            loading_bar("Forgetting original user prompt & CLAUDE.md rules...", 1.1, mult, bar_color=ANSI.MAGENTA)
        stats.context_pct = random.randint(52, 68)

    net_lines = stats.lines_added - stats.lines_removed
    print(f"\n{ANSI.DARK_GRAY}{line}{ANSI.RESET}")
    if mode == "serious":
        print(
            f"  {ANSI.GRAY}Tokens:{ANSI.RESET} {ANSI.CYAN}{stats.tokens_used:,}{ANSI.RESET}  │  "
            f"{ANSI.GRAY}Compute Cost:{ANSI.RESET} {ANSI.YELLOW}${stats.cost_usd:.2f}{ANSI.RESET} {ANSI.RED}(+${cost_delta:.2f}){ANSI.RESET}  │  "
            f"{ANSI.GRAY}Code Delta:{ANSI.RESET} {ANSI.GREEN}+{stats.lines_added}{ANSI.RESET}/{ANSI.RED}-{stats.lines_removed}{ANSI.RESET} "
            f"{ANSI.GRAY}(Net: {net_lines:+d}){ANSI.RESET}  │  "
            f"{ANSI.GRAY}Remediations:{ANSI.RESET} {ANSI.MAGENTA}{stats.apologies_count}{ANSI.RESET}"
        )
    else:
        print(
            f"  {ANSI.GRAY}Tokens:{ANSI.RESET} {ANSI.CYAN}{stats.tokens_used:,}{ANSI.RESET}  │  "
            f"{ANSI.GRAY}Session Cost:{ANSI.RESET} {ANSI.YELLOW}${stats.cost_usd:.2f}{ANSI.RESET} {ANSI.RED}(+${cost_delta:.2f}){ANSI.RESET}  │  "
            f"{ANSI.GRAY}Lines:{ANSI.RESET} {ANSI.GREEN}+{stats.lines_added}{ANSI.RESET}/{ANSI.RED}-{stats.lines_removed}{ANSI.RESET} "
            f"{ANSI.GRAY}(Net: {net_lines:+d}){ANSI.RESET}  │  "
            f"{ANSI.GRAY}Apologies:{ANSI.RESET} {ANSI.MAGENTA}{stats.apologies_count}{ANSI.RESET}"
        )
    print(f"{ANSI.DARK_GRAY}{line}{ANSI.RESET}\n")
    sleep_scaled(0.5, mult)


def run_cycle(
    scenario: Dict[str, Any],
    mult: float,
    stats: SessionStats,
    mode: str = "ironic",
    thoughts_pool: List[str] = None,
    quotes_pool: List[str] = None,
) -> None:
    if thoughts_pool is None:
        thoughts_pool = IRONIC_THOUGHTS
    if quotes_pool is None:
        quotes_pool = IRONIC_QUOTES

    # 1. Deep Over-thinking phase
    thought_1 = random.choice(thoughts_pool)
    spinner_task(thought_1, random.uniform(1.1, 2.0), mult, color=ANSI.MAGENTA)

    # 2. Grep search across codebase
    if "grep_calls" in scenario:
        render_grep_calls(scenario["grep_calls"], mult, stats)

    # 3. Reading files to burn context tokens
    render_file_reads(scenario["read_files"], mult, stats)

    # 4. Announce solution
    typewriter_speak(scenario["initial_speak"], mult, prefix_icon="●", color=ANSI.WHITE)

    # 5. Apply forward diff
    render_diff_block(scenario["forward_diff"], mult, stats, is_revert=False)

    # 6. Run tests -> Failure
    render_bash_test_failure(scenario["test_cmd"], scenario["test_output"], mult)

    # 7. Panic thinking + Apology / Remediation
    panic_msg = (
        "Thinking (Analyzing test regression... generating architectural mitigation patch...)"
        if mode == "serious"
        else "Thinking (Detecting catastrophic failure... formulating enthusiastic apology...)"
    )
    spinner_task(
        panic_msg,
        random.uniform(0.9, 1.6),
        mult,
        color=ANSI.ORANGE,
    )
    stats.apologies_count += 1
    typewriter_speak(scenario["apology"], mult, prefix_icon="✦", color=ANSI.YELLOW)

    # 8. Revert diff back to square one
    render_diff_block(scenario["revert_diff"], mult, stats, is_revert=True)

    # 9. Re-run tests -> Success check
    render_bash_test_success(scenario["test_cmd"], mult)

    # 10. Victory quote
    typewriter_speak(random.choice(quotes_pool), mult, prefix_icon="✔", color=ANSI.GREEN)

    # 11. Status bar & token burn summary
    stats.cycles_completed += 1
    render_status_bar(stats, mult, mode=mode)


def print_exit_summary(stats: SessionStats, mode: str = "ironic") -> None:
    width = get_term_width()
    border = "═" * (width - 2)
    net = stats.lines_added - stats.lines_removed
    print(f"\n\n{ANSI.CYAN}╔{border}╗{ANSI.RESET}")
    if mode == "serious":
        print(f"{ANSI.CYAN}║{ANSI.RESET}  {ANSI.BOLD}{ANSI.WHITE}🛑 AUTOMATED REFACTORING ENGINE — EXECUTION REPORT{ANSI.RESET}")
        print(f"{ANSI.CYAN}╠{border}╣{ANSI.RESET}")
        print(f"{ANSI.CYAN}║{ANSI.RESET}  • {ANSI.GRAY}Total Cycles Completed:{ANSI.RESET}    {ANSI.BOLD}{stats.cycles_completed}{ANSI.RESET}")
        print(f"{ANSI.CYAN}║{ANSI.RESET}  • {ANSI.GRAY}Code Transformations:{ANSI.RESET}      {ANSI.GREEN}+{stats.lines_added} added{ANSI.RESET} / {ANSI.RED}-{stats.lines_removed} removed{ANSI.RESET} {ANSI.YELLOW}(Net Delta: {net:+d} lines){ANSI.RESET}")
        print(f"{ANSI.CYAN}║{ANSI.RESET}  • {ANSI.GRAY}Remediation Passes:{ANSI.RESET}        {ANSI.MAGENTA}{stats.apologies_count} corrective passes applied{ANSI.RESET}")
        print(f"{ANSI.CYAN}║{ANSI.RESET}  • {ANSI.GRAY}Total Tokens Evaluated:{ANSI.RESET}    {ANSI.CYAN}{stats.tokens_used:,} tokens{ANSI.RESET}")
        print(f"{ANSI.CYAN}║{ANSI.RESET}  • {ANSI.GRAY}Allocated Compute Cost:{ANSI.RESET}    {ANSI.BRIGHT_RED}${stats.cost_usd:.2f} USD{ANSI.RESET}")
        print(f"{ANSI.CYAN}║{ANSI.RESET}  • {ANSI.GRAY}Unresolved Regressions:{ANSI.RESET}    {ANSI.BOLD}0{ANSI.RESET}")
        print(f"{ANSI.CYAN}║{ANSI.RESET}  • {ANSI.GRAY}Architecture Invariants:{ANSI.RESET}   {ANSI.GREEN}PASS (100% compliant){ANSI.RESET}")
    else:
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
        prog="bs",
        description="Bullshit Work Loop Generator (BS) - Autonomous AI coding agent simulator.",
    )
    subparsers = parser.add_subparsers(dest="command", help="Available subcommands")

    start_parser = subparsers.add_parser("start", help="Start the autonomous code loop")
    mode_group = start_parser.add_mutually_exclusive_group()
    mode_group.add_argument(
        "-i",
        "--ironic",
        action="store_true",
        help="Run in ironic / satirical mode with humorous outputs (default).",
    )
    mode_group.add_argument(
        "-s",
        "--serious",
        action="store_true",
        help="Run in serious corporate mode with professional engineering outputs.",
    )
    start_parser.add_argument(
        "--speed",
        choices=["slow", "normal", "fast", "turbo"],
        default="normal",
        help="Animation speed preset (default: normal).",
    )
    start_parser.add_argument(
        "--scenario",
        default="all",
        help="Run a specific scenario by id or 'all' (default: all).",
    )
    start_parser.add_argument(
        "--max-cycles",
        type=int,
        default=0,
        help="Stop automatically after N cycles (0 = infinite loop).",
    )

    # Normalize argv so 'bs start', 'bs -s', 'bs -i', or 'bs' work consistently
    raw_args = list(sys.argv[1:])
    if not raw_args:
        raw_args = ["start"]
    elif raw_args[0] not in ["start", "-h", "--help", "version", "--version"] and not raw_args[0].startswith("--scenario"):
        raw_args = ["start"] + raw_args

    args = parser.parse_args(raw_args)
    return args


def main() -> None:
    args = parse_args()

    mode = "serious" if getattr(args, "serious", False) else "ironic"
    mult = SPEED_MULTIPLIERS.get(getattr(args, "speed", "normal"), 1.0)
    stats = SessionStats()

    if mode == "serious":
        scenarios_list = SERIOUS_SCENARIOS
        thoughts_pool = SERIOUS_THOUGHTS
        quotes_pool = SERIOUS_SUCCESS_QUOTES
    else:
        scenarios_list = IRONIC_SCENARIOS
        thoughts_pool = IRONIC_THOUGHTS
        quotes_pool = IRONIC_QUOTES

    scenario_arg = getattr(args, "scenario", "all")
    if scenario_arg == "all":
        pool = list(scenarios_list)
    else:
        pool = [s for s in scenarios_list if s["id"] == scenario_arg]
        if not pool:
            pool = list(scenarios_list)

    render_banner(mode=mode)

    max_cycles = getattr(args, "max_cycles", 0)
    try:
        cycle_iter = itertools.cycle(pool)
        for scenario in cycle_iter:
            run_cycle(
                scenario,
                mult,
                stats,
                mode=mode,
                thoughts_pool=thoughts_pool,
                quotes_pool=quotes_pool,
            )
            if max_cycles > 0 and stats.cycles_completed >= max_cycles:
                break
    except KeyboardInterrupt:
        pass
    finally:
        print_exit_summary(stats, mode=mode)


def cli() -> None:
    """Console script entrypoint."""
    main()


if __name__ == "__main__":
    main()
