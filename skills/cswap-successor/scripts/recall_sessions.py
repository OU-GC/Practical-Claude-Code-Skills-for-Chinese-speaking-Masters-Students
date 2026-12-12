#!/usr/bin/env python3
"""Recall earlier Claude Code sessions for a project folder.

Reads the local transcripts in ~/.claude/projects/*/*.jsonl, keeps the
sessions that started in the given folder (or one of its subfolders), and
prints:
  1. a list of those sessions (newest first)
  2. the skills they invoked
  3. the files they edited
  4. a condensed transcript of the chosen session(s): the latest compaction
     summary in full, then user/assistant text and one-line tool calls.
     Thinking blocks and tool results are left out.

Read-only. Standard library only. Python 3.8+.

Usage:
  python recall_sessions.py                     # latest earlier session for the current folder
  python recall_sessions.py --list              # list sessions only
  python recall_sessions.py --session 2         # dump session #2 from the list
  python recall_sessions.py --sessions 2        # dump the 2 latest sessions
  python recall_sessions.py --cwd "C:/path/to/project" --max-chars 60000
"""
import argparse
import datetime as dt
import glob
import json
import os
import re
import sys
from collections import Counter

SYSTEM_TAG_RE = re.compile(
    r"<(system-reminder|ide_selection|ide_opened_file|local-command-stdout|local-command-stderr)"
    r"[^>]*>.*?</\1>",
    re.S,
)
COMMAND_NAME_RE = re.compile(r"<command-name>\s*/?([^<\s]+)\s*</command-name>")
COMMAND_ARGS_RE = re.compile(r"<command-args>(.*?)</command-args>", re.S)
TAG_RE = re.compile(r"</?[a-zA-Z_-]+[^>]*>")

# Built-in Claude Code commands: not skills, so they are not listed as such.
BUILTIN_COMMANDS = {
    "add-dir", "agents", "autocompact", "bug", "clear", "compact", "config", "context",
    "cost", "doctor", "effort", "exit", "export", "fast", "feedback", "help", "hooks",
    "ide", "init", "login", "logout", "mcp", "memory", "model", "output-style",
    "permissions", "plugin", "plugins", "pr-comments", "release-notes", "rename",
    "resume", "rewind", "status", "statusline", "terminal-setup", "theme", "todos",
    "upgrade", "usage", "vim",
}

TOOL_SUMMARY_KEYS = (
    "skill", "description", "command", "file_path", "path", "pattern",
    "url", "query", "prompt", "subagent_type", "task",
)


def norm(p):
    return os.path.normcase(os.path.normpath(p)) if p else ""


def within(child, parent):
    c, p = norm(child), norm(parent)
    return c == p or c.startswith(p.rstrip("\\/") + os.sep)


def projects_root():
    base = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.join(os.path.expanduser("~"), ".claude")
    return os.path.join(base, "projects")


def parse_ts(s):
    if not s:
        return None
    try:
        return dt.datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone()
    except ValueError:
        return None


def fmt_ts(t):
    return t.strftime("%Y-%m-%d %H:%M") if t else "?"


def clip(s, n):
    s = s.strip()
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def one_line(s):
    return re.sub(r"\s+", " ", s).strip()


def read_records(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                yield json.loads(line)
            except json.JSONDecodeError:
                continue


def first_cwd(path):
    for i, d in enumerate(read_records(path)):
        if d.get("cwd"):
            return d["cwd"]
        if i > 400:
            break
    return None


def clean_user_text(text):
    """Strip injected system blocks; turn slash-command wrappers into '/name args'."""
    cmd = COMMAND_NAME_RE.search(text)
    if cmd:
        args = COMMAND_ARGS_RE.search(text)
        a = one_line(args.group(1)) if args else ""
        return ("/" + cmd.group(1) + (" " + a if a else "")).strip()
    text = SYSTEM_TAG_RE.sub("", text)
    if text.lstrip().startswith("<"):
        text = TAG_RE.sub("", text)
    return text.strip()


def tool_line(block):
    name = block.get("name", "?")
    inp = block.get("input") or {}
    parts = []
    for k in TOOL_SUMMARY_KEYS:
        v = inp.get(k)
        if isinstance(v, str) and v.strip():
            parts.append("%s=%s" % (k, clip(one_line(v), 140)))
        if len(parts) >= 2:
            break
    return "[tool] %s %s" % (name, " ".join(parts))


def scan_session(path):
    """Return metadata plus condensed entries for one transcript file."""
    info = {
        "path": path,
        "id": os.path.splitext(os.path.basename(path))[0],
        "title": None,
        "start": None,
        "end": None,
        "n_user": 0,
        "n_assistant": 0,
        "first_prompt": None,
        "skills": Counter(),
        "edited": [],
        "entries": [],          # list of (kind, text)
        "last_summary_idx": None,
    }
    for d in read_records(path):
        t = d.get("type")
        if t == "custom-title" and d.get("customTitle"):
            info["title"] = d["customTitle"]
            continue
        if t not in ("user", "assistant") or d.get("isSidechain"):
            continue
        ts = parse_ts(d.get("timestamp"))
        if ts:
            info["start"] = info["start"] or ts
            info["end"] = ts
        msg = d.get("message") or {}
        content = msg.get("content")

        if t == "user":
            if d.get("isCompactSummary"):
                text = content if isinstance(content, str) else " ".join(
                    b.get("text", "") for b in (content or []) if isinstance(b, dict))
                info["entries"].append(("summary", SYSTEM_TAG_RE.sub("", text).strip()))
                info["last_summary_idx"] = len(info["entries"]) - 1
                continue
            if d.get("isMeta"):
                continue
            texts = []
            if isinstance(content, str):
                texts.append(content)
            elif isinstance(content, list):
                for b in content:
                    if isinstance(b, dict) and b.get("type") == "text":
                        texts.append(b.get("text", ""))
            for raw in texts:
                txt = clean_user_text(raw)
                if not txt:
                    continue
                m = re.match(r"/(\S+)", txt)
                if m and COMMAND_NAME_RE.search(raw) and m.group(1) not in BUILTIN_COMMANDS:
                    info["skills"][m.group(1)] += 1
                info["n_user"] += 1
                info["first_prompt"] = info["first_prompt"] or txt
                info["entries"].append(("user", txt))
        else:
            if not isinstance(content, list):
                continue
            for b in content:
                if not isinstance(b, dict):
                    continue
                bt = b.get("type")
                if bt == "text" and b.get("text", "").strip():
                    info["n_assistant"] += 1
                    info["entries"].append(("assistant", b["text"].strip()))
                elif bt == "tool_use":
                    name = b.get("name")
                    inp = b.get("input") or {}
                    if name == "Skill" and inp.get("skill"):
                        info["skills"][inp["skill"]] += 1
                    if name in ("Edit", "Write", "NotebookEdit", "MultiEdit"):
                        fp = inp.get("file_path") or inp.get("notebook_path")
                        if fp:
                            if fp in info["edited"]:
                                info["edited"].remove(fp)
                            info["edited"].append(fp)
                    info["entries"].append(("tool", tool_line(b)))
    return info


def render_entries(info, max_chars):
    entries = info["entries"]
    caps = {"summary": 20000, "user": 2500, "assistant": 1800, "tool": 220}
    labels = {"summary": "=== COMPACTION SUMMARY (covers everything before it) ===",
              "user": "USER:", "assistant": "CLAUDE:", "tool": ""}

    start = info["last_summary_idx"] if info["last_summary_idx"] is not None else 0
    picked = entries[start:]
    skipped_before = start

    def fmt(e):
        kind, text = e
        body = clip(text, caps[kind])
        return body if kind == "tool" else "%s\n%s" % (labels[kind], body)

    blocks = [fmt(e) for e in picked]
    total = sum(len(b) + 2 for b in blocks)
    omitted = 0
    if total > max_chars and len(blocks) > 2:
        head = blocks[:1]
        budget = max_chars - len(head[0]) - 200
        tail = []
        for b in reversed(blocks[1:]):
            if budget - (len(b) + 2) < 0:
                break
            tail.append(b)
            budget -= len(b) + 2
        tail.reverse()
        omitted = len(blocks) - 1 - len(tail)
        blocks = head + ["... [%d earlier entries omitted to fit --max-chars; "
                         "rerun with a larger --max-chars to see them] ..." % omitted] + tail
    out = []
    if skipped_before:
        out.append("(%d entries before the latest compaction summary are not shown; "
                    "the summary covers them.)" % skipped_before)
    out.extend(blocks)
    return "\n\n".join(out)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cwd", default=os.getcwd(), help="project folder (default: current folder)")
    ap.add_argument("--list", action="store_true", help="only list sessions")
    ap.add_argument("--session", type=int, help="dump this session number from the list (1 = newest)")
    ap.add_argument("--sessions", type=int, default=1, help="dump the N newest sessions (default 1)")
    ap.add_argument("--max-chars", type=int, default=40000, help="transcript budget per session (default 40000)")
    ap.add_argument("--include-current", action="store_true", help="do not exclude the running session")
    ap.add_argument("--limit", type=int, default=15, help="max sessions to list (default 15)")
    args = ap.parse_args()

    root = projects_root()
    if not os.path.isdir(root):
        print("No transcript folder found at %s" % root)
        return 1

    current = os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    files = [f for f in glob.glob(os.path.join(root, "*", "*.jsonl"))]
    files.sort(key=os.path.getmtime, reverse=True)

    matches = []
    for f in files:
        sid = os.path.splitext(os.path.basename(f))[0]
        if sid == current and not args.include_current:
            continue
        c = first_cwd(f)
        if c and within(c, args.cwd):
            matches.append((f, c))
        if len(matches) >= args.limit:
            break

    print("# Earlier Claude Code sessions for: %s" % args.cwd)
    if current and not args.include_current:
        print("(the running session %s is excluded)" % current[:8])
    if not matches:
        print("\nNo earlier sessions found for this folder or its subfolders.")
        return 0

    infos = [scan_session(f) for f, _ in matches]
    infos = [i for i in infos if i["n_user"] or i["last_summary_idx"] is not None]
    if not infos:
        print("\nOnly empty sessions found.")
        return 0

    print("\n## Sessions (newest first)")
    for n, (i, (_, c)) in enumerate(zip(infos, matches), 1):
        rel = os.path.relpath(c, args.cwd) if within(c, args.cwd) else c
        sub = "" if rel in (".", "") else "  [started in %s]" % rel
        print("%2d. %s  %s → %s  user msgs=%d%s\n    title: %s\n    first prompt: %s" % (
            n, i["id"][:8], fmt_ts(i["start"]), fmt_ts(i["end"]), i["n_user"], sub,
            i["title"] or "-", clip(one_line(i["first_prompt"] or "-"), 120)))

    skills = Counter()
    for i in infos:
        skills.update(i["skills"])
    print("\n## Skills / slash commands invoked in these sessions (count)")
    if skills:
        for name, cnt in skills.most_common():
            print("- %s  (%d)" % (name, cnt))
    else:
        print("- none recorded")

    if args.list:
        return 0

    if args.session:
        if not 1 <= args.session <= len(infos):
            print("\n--session must be between 1 and %d" % len(infos))
            return 1
        chosen = [infos[args.session - 1]]
    else:
        chosen = infos[: max(1, args.sessions)]

    for i in chosen:
        print("\n## Files edited in session %s (most recent last)" % i["id"][:8])
        if i["edited"]:
            for fp in i["edited"][-30:]:
                print("- %s%s" % (fp, "" if os.path.exists(fp) else "   (no longer exists)"))
        else:
            print("- none")
        print("\n## Condensed transcript of session %s (%s → %s)\n" % (
            i["id"][:8], fmt_ts(i["start"]), fmt_ts(i["end"])))
        print(render_entries(i, args.max_chars))
    return 0


if __name__ == "__main__":
    sys.exit(main())
