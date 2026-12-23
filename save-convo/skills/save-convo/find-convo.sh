#!/usr/bin/env bash
# Find Claude Code JSONL conversation files for the current project.
# Usage:
#   find-convo.sh                  # list all convos with first human message
#   find-convo.sh "keyword"        # grep for keyword in human messages
#
# The project path is derived from CWD, matching Claude Code's convention.

set -euo pipefail

PROJECT_DIR="$HOME/.claude/projects/-$(pwd | tr '/' '-' | sed 's/^-//')"

if [ ! -d "$PROJECT_DIR" ]; then
  echo "No Claude Code project dir found at: $PROJECT_DIR" >&2
  exit 1
fi

KEYWORD="${1:-}"

python3 - "$PROJECT_DIR" "$KEYWORD" << 'PYEOF'
import json, sys, os, glob
from datetime import datetime

project_dir = sys.argv[1]
keyword = sys.argv[2] if len(sys.argv) > 2 else ""

files = sorted(glob.glob(os.path.join(project_dir, "*.jsonl")),
               key=os.path.getmtime, reverse=True)

for fpath in files:
    fname = os.path.basename(fpath)
    size_kb = os.path.getsize(fpath) / 1024
    mtime = datetime.fromtimestamp(os.path.getmtime(fpath)).strftime("%Y-%m-%d %H:%M")

    human_msgs = []
    with open(fpath) as f:
        for line in f:
            if not line.strip():
                continue
            try:
                entry = json.loads(line)
            except json.JSONDecodeError:
                continue
            if entry.get("type") == "user":
                content = entry.get("message", {}).get("content", "")
                if isinstance(content, str) and content.strip():
                    clean = content.strip()
                    if not clean.startswith("<system-reminder>"):
                        human_msgs.append(clean)

    if keyword:
        matches = [m for m in human_msgs if keyword.lower() in m.lower()]
        if not matches:
            continue

    first_msg = human_msgs[0] if human_msgs else "(no human messages)"
    first_msg_preview = first_msg[:120] + ("..." if len(first_msg) > 120 else "")

    print(f"{fname}  ({size_kb:.0f}KB, {mtime})")
    print(f"  First: {first_msg_preview}")
    print(f"  Turns: {len(human_msgs)} human messages")
    if keyword:
        print(f"  Matches for '{keyword}':")
        for m in matches[:3]:
            print(f"    - {m[:120]}...")
    print()
PYEOF
