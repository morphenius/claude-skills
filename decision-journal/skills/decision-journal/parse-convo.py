#!/usr/bin/env python3
"""Parse a Claude Code JSONL conversation into clean dialogue.

Usage: parse-convo.py <path-to-jsonl>

Outputs markdown-formatted dialogue with tool actions summarized in
*[italicized brackets]* — ready for editing into a convo log.
"""

import json, sys

def summarize_tool(name, inp):
    if name == "Read":
        fp = inp.get("file_path", "")
        return f"[reads {fp.split('/')[-1]}]"
    elif name == "Write":
        fp = inp.get("file_path", "")
        return f"[writes {fp.split('/')[-1]}]"
    elif name == "Edit":
        fp = inp.get("file_path", "")
        return f"[edits {fp.split('/')[-1]}]"
    elif name == "Glob":
        return f"[searches for {inp.get('pattern', '')}]"
    elif name == "Grep":
        return f"[greps for {inp.get('pattern', '')}]"
    elif name == "Bash":
        desc = inp.get("description", inp.get("command", "")[:80])
        return f"[bash: {desc}]"
    elif name == "Skill":
        return f"[invokes skill: {inp.get('skillName', '')}]"
    elif name == "Agent":
        return f"[agent: {inp.get('prompt', '')[:80]}]"
    elif name == "WebFetch":
        return f"[fetches {inp.get('url', '')[:60]}]"
    elif name == "ToolSearch":
        return "[ToolSearch]"
    else:
        return f"[{name}]"

def main():
    if len(sys.argv) < 2:
        print(__doc__, file=sys.stderr)
        sys.exit(1)

    with open(sys.argv[1]) as f:
        lines = [json.loads(l) for l in f if l.strip()]

    output = []
    for entry in lines:
        typ = entry.get("type")
        msg = entry.get("message", {})
        role = msg.get("role")
        content = msg.get("content", "")

        if typ == "user" and role == "user":
            text = content if isinstance(content, str) else ""
            if text.strip() and not text.strip().startswith("<system-reminder>"):
                output.append(f"**Human:** {text.strip()}")

        elif typ == "assistant" and role == "assistant":
            if isinstance(content, list):
                texts = []
                tool_uses = []
                for block in content:
                    if block.get("type") == "text":
                        t = block.get("text", "").strip()
                        if t:
                            texts.append(t)
                    elif block.get("type") == "tool_use":
                        tool_uses.append(
                            summarize_tool(block.get("name", ""), block.get("input", {}))
                        )

                parts = []
                if tool_uses:
                    parts.append("*" + ", ".join(tool_uses) + "*")
                if texts:
                    parts.append("\n".join(texts))
                if parts:
                    output.append("**Assistant:** " + "\n".join(parts))
            elif isinstance(content, str) and content.strip():
                output.append(f"**Assistant:** {content.strip()}")

    print("\n\n".join(output))
    print(f"\n\n--- STATS: {len(output)} turns, {sum(len(t) for t in output)} chars ---",
          file=sys.stderr)

if __name__ == "__main__":
    main()
