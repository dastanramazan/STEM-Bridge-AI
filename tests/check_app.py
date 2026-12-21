#!/usr/bin/env python3
"""Zero-dependency static & accessibility smoke checks for STEM Bridge AI."""

import os
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX_PATH = os.path.join(ROOT, "index.html")
README_PATH = os.path.join(ROOT, "README.md")


def fail(msg):
    print(f"FAIL: {msg}")
    return False


def ok(msg):
    print(f"PASS: {msg}")
    return True


def main():
    passed = True
    with open(INDEX_PATH, encoding="utf-8") as f:
        html = f.read()
    with open(README_PATH, encoding="utf-8") as f:
        readme = f.read()

    # 1. CSS custom properties
    style_block = html.split("<style>", 1)[1].split("</style>", 1)[0]
    defined = set(re.findall(r"(--[a-zA-Z0-9_-]+)\s*:", style_block))
    used = set(re.findall(r"var\((--[a-zA-Z0-9_-]+)", html))
    undef = sorted(used - defined)
    if undef:
        passed &= fail(f"Undefined CSS variables: {undef}")
    else:
        passed &= ok(f"All {len(used)} CSS custom properties are defined")

    # 2. No native alert() / confirm()
    lines = html.splitlines()
    native_dialogs = [
        (i, line.strip())
        for i, line in enumerate(lines, 1)
        if re.search(r"\b(alert|confirm)\s*\(", line)
    ]
    if native_dialogs:
        passed &= fail(f"Native alert/confirm found: {native_dialogs[:5]}")
    else:
        passed &= ok("No native alert() or confirm() calls")

    # 3. Form labels in static <main>
    main_html = html.split("<main", 1)[1].split("</main>", 1)[0]
    labels = set(re.findall(r'for="([^"]+)"', main_html))
    missing_labels = []
    for m in re.finditer(r'<(select|textarea)\b[^>]*id="([^"]+)"[^>]*>', main_html):
        ctrl_id = m.group(2)
        if ctrl_id == "feedbackLang":
            continue  # wrapped inside <label class="fb-lang">
        if ctrl_id not in labels and "aria-label" not in m.group(0):
            missing_labels.append(ctrl_id)
    if missing_labels:
        passed &= fail(f"Form controls missing <label for>: {missing_labels}")
    else:
        passed &= ok("All static form controls in <main> have labels")

    # 4. Static dialogs have aria-labelledby
    bad_dialogs = [
        i
        for i, line in enumerate(lines, 1)
        if 'role="dialog"' in line and "aria-labelledby" not in line and "querySelector" not in line
    ]
    if bad_dialogs:
        passed &= fail(f"Dialogs missing aria-labelledby at lines: {bad_dialogs}")
    else:
        passed &= ok("All static role=dialog elements have aria-labelledby")

    # 5. Version matches README badge
    vm = re.search(r"const APP_VERSION = '([^']+)';", html)
    rm = re.search(r"img\.shields\.io/badge/Version-([0-9.]+)-", readme)
    if not vm or not rm or vm.group(1) != rm.group(1):
        passed &= fail(f"Version mismatch: index.html={vm and vm.group(1)}, README={rm and rm.group(1)}")
    else:
        passed &= ok(f"APP_VERSION matches README badge ({vm.group(1)})")

    # 6. README local image links exist
    missing_imgs = []
    for m in re.finditer(r"!\[[^\]]*\]\(([^)]+)\)", readme):
        target = m.group(1)
        if target.startswith(("http://", "https://")):
            continue
        if not os.path.exists(os.path.join(ROOT, target)):
            missing_imgs.append(target)
    if missing_imgs:
        passed &= fail(f"Missing README image files: {missing_imgs}")
    else:
        passed &= ok("All local README screenshot paths exist")

    # 7. Secret scan (obvious real key prefixes)
    secret_patterns = [r"AIza[0-9A-Za-z_-]{30,}", r"sk-ant-[0-9A-Za-z_-]{20,}", r"sk-proj-[0-9A-Za-z_-]{20,}"]
    leaks = []
    for rel in ["index.html", "lesson.html", "google-apps-script/Code.gs"]:
        p = os.path.join(ROOT, rel)
        if not os.path.exists(p):
            continue
        with open(p, encoding="utf-8") as f:
            content = f.read()
        for pat in secret_patterns:
            if re.search(pat, content):
                leaks.append((rel, pat))
    if leaks:
        passed &= fail(f"Possible hardcoded API key found: {leaks}")
    else:
        passed &= ok("No obvious hardcoded API keys found")

    # 8. JS syntax check for main inline script (node or macOS jsc)
    main_js = html.split("<script>", 2)[2].split("</script>", 1)[0]
    node = shutil.which("node")
    jsc = "/System/Library/Frameworks/JavaScriptCore.framework/Versions/Current/Helpers/jsc"
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as tmp:
        tmp_path = tmp.name
        if node:
            tmp.write(main_js)
        else:
            tmp.write("new Function(" + repr(main_js) + ");")
    try:
        if node:
            res = subprocess.run([node, "--check", tmp_path], capture_output=True, text=True)
        elif os.path.exists(jsc):
            res = subprocess.run([jsc, tmp_path], capture_output=True, text=True)
        else:
            res = None
        if res is None:
            ok("Skipped JS syntax check (neither node nor jsc found)")
        elif res.returncode != 0:
            passed &= fail(f"JavaScript syntax error: {res.stderr or res.stdout}")
        else:
            passed &= ok(f"Main inline JavaScript syntax valid ({'node' if node else 'jsc'})")
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)

    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
