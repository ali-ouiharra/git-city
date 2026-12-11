#!/usr/bin/env python3
"""
Git-City - Transforme ton historique Git en une skyline ASCII animée dans ton terminal.
Zéro dépendance externe. Python 3.8+
"""

import subprocess
import sys
from collections import Counter
from pathlib import Path

CYAN = "\033[96m"
YELLOW = "\033[93m"
GREEN = "\033[92m"
MAGENTA = "\033[95m"
GRAY = "\033[90m"
BOLD = "\033[1m"
RESET = "\033[0m"

def get_git_file_activity() -> Counter:
    try:
        output = subprocess.check_output(
            ["git", "log", "--pretty=format:", "--name-only", "-n", "200"],
            stderr=subprocess.DEVNULL,
            text=True,
        )
    except Exception:
        print(f"{YELLOW}⚠️  Lance git-city à l'intérieur d'un dépôt Git !{RESET}")
        sys.exit(1)

    files = [line.strip() for line in output.splitlines() if line.strip()]
    return Counter(files)

def render_city(activity: Counter, max_buildings: int = 10):
    if not activity:
        print("Aucun commit trouvé dans ce dépôt.")
        return

    top_files = activity.most_common(max_buildings)
    max_commits = top_files[0][1]
    max_height = 12

    print(f"\n{BOLD}{CYAN}🏙️  WELCOME TO GIT-CITY — Skyline de ton code{RESET}\n")

    for level in range(max_height, 0, -1):
        row = "  "
        for filename, count in top_files:
            height = max(1, int((count / max_commits) * max_height))
            if level == height + 1:
                row += f"  {GRAY}▲{RESET}   "
            elif level <= height:
                win = f"{YELLOW}▪{RESET}" if (level + count) % 2 == 0 else f"{CYAN}▫{RESET}"
                row += f" {GRAY}│{RESET}{win}{win}{GRAY}│{RESET}  "
            else:
                row += "      "
        print(row)

    print(f"  {GREEN}{'═' * (len(top_files) * 6)}{RESET}")

    print(f"\n{BOLD}🏢 Quartiers principaux (Top fichiers modifiés) :{RESET}")
    for idx, (filename, count) in enumerate(top_files, 1):
        short_name = Path(filename).name
        print(f"  {MAGENTA}#{idx:02d}{RESET} {short_name:<22} {GRAY}({count} commits){RESET}")
    print()

def main():
    activity = get_git_file_activity()
    render_city(activity)

if __name__ == "__main__":
    main()
