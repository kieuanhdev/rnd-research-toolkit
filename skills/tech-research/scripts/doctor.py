#!/usr/bin/env python3
"""Check the tools the research plugin needs and print how to fix what is missing.

    python3 doctor.py          # kiểm tra, in lệnh sửa
    python3 doctor.py --fix    # in danh sách lệnh cài, hỏi xác nhận, cài rồi kiểm tra lại
    python3 doctor.py --fix --yes   # như trên nhưng không hỏi (dùng khi người dùng đã đồng ý)

Login steps (notebooklm login, gh auth login) are never run for the user.

Exit code 0 when every required check passes, 1 otherwise.
"""
import argparse
import importlib.util
import os
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import add_lang_arg, tr  # noqa: E402
from render_infographic import find_chrome  # noqa: E402


def run(cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        return r.returncode == 0, (r.stdout + r.stderr).strip()
    except Exception as e:
        return False, str(e)


def install_plan():
    """Commands that can install what is missing. Logins are excluded on purpose."""
    pip = [sys.executable, "-m", "pip", "install", "--user"]
    pipx = shutil.which("pipx")

    def py_tool(pkg):
        return [pipx, "install", pkg] if pipx else pip + [pkg]

    plan = []
    if not shutil.which("yt-dlp"):
        plan.append(py_tool("yt-dlp"))
    if not shutil.which("notebooklm"):
        plan.append(py_tool("notebooklm-py"))
    if importlib.util.find_spec("playwright") is None:
        plan.append(pip + ["playwright"])
    if not find_chrome():
        plan.append([sys.executable, "-m", "playwright", "install", "chromium"])
    return plan


def apply_fix(assume_yes, lang="vi"):
    plan = install_plan()
    if not plan:
        print(tr("nothing_to_install", lang))
        return
    print(tr("will_run", lang))
    for c in plan:
        print("  " + " ".join(c))
    if not assume_yes:
        if not sys.stdin.isatty() or input(tr("continue_prompt", lang)).strip().lower() != "y":
            print(tr("cancelled", lang))
            return
    for c in plan:
        print("\n$ " + " ".join(c))
        if subprocess.run(c).returncode != 0:
            print(tr("command_failed", lang))
    print("\n" + tr("login_yourself", lang) + "\n")


def render(rows, lang="vi"):
    lines = []
    failed_required = False
    for label, ok, required, fix in rows:
        mark = "OK  " if ok else (tr("missing", lang) if required else tr("optional", lang))
        lines.append(f"[{mark}] {label}" + ("" if ok else f"  ->  {fix}"))
        failed_required |= (not ok and required)
    lines.append("\n" + tr("not_ready" if failed_required else "ready", lang))
    return "\n".join(lines), failed_required


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fix", action="store_true")
    ap.add_argument("--yes", action="store_true")
    add_lang_arg(ap)
    args = ap.parse_args()
    lang = args.lang
    if args.fix:
        apply_fix(args.yes, lang)
    rows = []  # (label, ok, required, fix)
    rows.append(("Python >= 3.9", sys.version_info >= (3, 9), True, tr("python_fix", lang)))
    rows.append(("yt-dlp", bool(shutil.which("yt-dlp")), True, "pipx install yt-dlp"))
    has_nlm = bool(shutil.which("notebooklm"))
    rows.append(("notebooklm-py", has_nlm, True, "pipx install notebooklm-py"))
    if has_nlm:
        ok, _ = run(["notebooklm", "auth", "check", "--test"])
        rows.append((tr("nlm_logged_in", lang), ok, True, "notebooklm login"))
    has_pw = importlib.util.find_spec("playwright") is not None
    rows.append((tr("playwright", lang), has_pw, False, "pip install --user playwright"))
    rows.append((tr("chrome", lang), bool(find_chrome()), False, tr("chrome_fix", lang)))
    gh = bool(shutil.which("gh")) and run(["gh", "auth", "status"])[0]
    rows.append((tr("gh_logged_in", lang), gh, False, "gh auth login"))

    text, failed_required = render(rows, lang)
    print(text)
    return 1 if failed_required else 0


if __name__ == "__main__":
    sys.exit(main())
