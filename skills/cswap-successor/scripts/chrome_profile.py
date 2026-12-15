#!/usr/bin/env python3
"""Find the Chrome profile that belongs to the active Claude Code account.

Claude in Chrome only connects when the extension is signed in to the same
account as Claude Code, so each account has its own Chrome profile. A profile
matches when its Google account is the email Claude Code is signed in with.

Reads ~/.claude.json and Chrome's "Local State" (names and emails only).
Never reads cookies, passwords or extension storage, never signs in or out.
With --open it opens a window of the matching profile, unless one is already
open. Windows only. Standard library only. Python 3.8+.

Usage:
  python chrome_profile.py            # report only
  python chrome_profile.py --open     # also open the matching profile if it is closed
"""
import argparse
import json
import os
import subprocess
import sys

EXTENSION_ID = "fcoeoabgfenejglbffodgkkbkcdhcgfn"  # Claude in Chrome


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def active_email():
    base = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.expanduser("~")
    account = load_json(os.path.join(base, ".claude.json")).get("oauthAccount") or {}
    return (account.get("emailAddress") or "").strip()


def chrome_exe():
    for var in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
        path = os.path.join(os.environ.get(var) or "", "Google", "Chrome", "Application", "chrome.exe")
        if os.path.isfile(path):
            return path
    return None


def chrome_running():
    out = subprocess.run(["tasklist", "/FI", "IMAGENAME eq chrome.exe", "/NH"],
                         stdout=subprocess.PIPE, stderr=subprocess.DEVNULL).stdout
    return b"chrome.exe" in out.lower()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--open", action="store_true", help="open the matching profile if it is closed")
    args = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    if sys.platform != "win32":
        print("status: unsupported (Windows only)")
        return 1
    try:
        email = active_email()
    except (OSError, ValueError) as e:
        print("status: cannot read the Claude Code account (%s)" % type(e).__name__)
        return 1
    if not email:
        print("status: Claude Code is not signed in with a claude.ai account")
        return 1
    print("Claude Code account: %s" % email)

    user_data = os.path.join(os.environ.get("LOCALAPPDATA") or "", "Google", "Chrome", "User Data")
    try:
        profiles = load_json(os.path.join(user_data, "Local State"))["profile"]
        cache = profiles["info_cache"]
    except (OSError, ValueError, KeyError) as e:
        print("status: cannot read the Chrome profiles (%s)" % type(e).__name__)
        return 1

    matches = [d for d, p in cache.items() if (p.get("user_name") or "").lower() == email.lower()]
    if not matches:
        print("status: no Chrome profile uses this Google account")
        for d, p in cache.items():
            print("- %s (%s): %s" % (p.get("name"), d, p.get("user_name") or "no Google account"))
        return 1

    def has_extension(d):
        return os.path.isdir(os.path.join(user_data, d, "Extensions", EXTENSION_ID))

    matches.sort(key=lambda d: not has_extension(d))
    directory = matches[0]
    print("Chrome profile: %s (%s)" % (cache[directory].get("name"), directory))
    if not has_extension(directory):
        print("status: the Claude extension is not installed in this profile")
        return 1

    if chrome_running() and directory in (profiles.get("last_active_profiles") or []):
        print("status: already open")
        return 0
    if not args.open:
        print("status: closed")
        return 0
    exe = chrome_exe()
    if not exe:
        print("status: chrome.exe not found")
        return 1
    subprocess.Popen([exe, "--profile-directory=%s" % directory],
                     stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                     creationflags=subprocess.DETACHED_PROCESS)
    print("status: opened")
    return 0


if __name__ == "__main__":
    sys.exit(main())
