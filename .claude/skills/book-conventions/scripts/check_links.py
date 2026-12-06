#!/usr/bin/env python3
"""Check relative links, images, and #anchors in the repository's Markdown.

Usage (from the repository root):
    python3 -I .claude/skills/book-conventions/scripts/check_links.py [path ...] [--include-archive]

With no path it checks every Markdown file in the repository. books-archive/ is
skipped unless --include-archive is given or a path inside it is passed.
Markdown links: fenced and inline code are ignored. Absolute URLs that point at
this repository (GitHub tree/blob/raw, raw.githubusercontent.com, jsDelivr @main)
are checked against the local tree on the main branch. Plain repo-root paths such
as `cd 02-x/code/09` or `working-directory: books-archive/02-x/code` are checked in
Markdown (including code blocks), YAML, shell scripts, and Makefiles.
Files ignored by git are skipped. Exit code 1 if anything is broken.
"""
import os
import re
import sys
import subprocess
import urllib.parse

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
SKIP_DIRS = {".git", ".claude"}
LINK = re.compile(r"(?:!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)|(?:src|href)=[\"']([^\"']+)[\"'])")
REPO_URL = re.compile(
    r"(?:github\.com/VersusControl/devops-ai-guidelines/(?:tree|blob|raw)/main/"
    r"|raw\.githubusercontent\.com/VersusControl/devops-ai-guidelines/main/"
    r"|cdn\.jsdelivr\.net/gh/VersusControl/devops-ai-guidelines@main/)([^)\s\"'#?<>]+)"
)
# Repo-root paths written as plain text (cd commands, CI working-directory, Argo CD path).
ROOT_PATH = re.compile(r"(?<![\w/.-])((?:books-archive/)?\d\d-[a-z0-9-]+/(?:code|images)(?:/[\w.-]+)*)")
TEXT_EXT = (".md", ".yaml", ".yml", ".sh", "Makefile")


def slug(heading):
    """GitHub-style heading anchor."""
    h = re.sub(r"<[^>]+>", "", heading.strip().lower())
    h = re.sub(r"[`*_~\[\]()]", "", h)
    h = re.sub(r"[^\w\- ]", "", h)
    return h.replace(" ", "-")


def strip_code(text):
    text = re.sub(r"^(```|~~~).*?^\1", "", text, flags=re.S | re.M)
    return re.sub(r"`[^`\n]*`", "", text)


_anchor_cache = {}


def anchors(path):
    if path not in _anchor_cache:
        seen, out = {}, set()
        for line in strip_code(open(path, errors="ignore").read()).splitlines():
            m = re.match(r"^#{1,6}\s+(.*?)\s*#*\s*$", line)
            if not m:
                continue
            s = slug(m.group(1))
            n = seen.get(s, 0)
            out.add(s if n == 0 else f"{s}-{n}")
            seen[s] = n + 1
        _anchor_cache[path] = out
    return _anchor_cache[path]


def check_root_paths(path, text):
    """Plain repo-root paths anywhere in the file, including code blocks."""
    bad = []
    for m in ROOT_PATH.finditer(text):
        p = m.group(1).split("$")[0].rstrip("/.")
        if not os.path.exists(os.path.join(ROOT, p)):
            bad.append(f"repo path missing: {m.group(1)}")
    return bad


def check_file(path):
    text = open(path, errors="ignore").read()
    bad = check_root_paths(path, text)
    if not path.endswith(".md"):
        return bad
    body = strip_code(text)
    for m in LINK.finditer(body):
        url = m.group(1) or m.group(2)
        if url.startswith(("mailto:", "data:", "//")):
            continue
        if url.startswith("http"):
            r = REPO_URL.search(url)
            if r and not os.path.exists(os.path.join(ROOT, urllib.parse.unquote(r.group(1)).rstrip("/"))):
                bad.append(f"repo URL target missing: {url}")
            continue
        target, _, frag = url.partition("#")
        target = urllib.parse.unquote(target)
        if target:
            base = ROOT if target.startswith("/") else os.path.dirname(path)
            tpath = os.path.normpath(os.path.join(base, target.lstrip("/")))
            if not os.path.exists(tpath):
                bad.append(f"missing: {url}")
                continue
        else:
            tpath = path
        if frag and tpath.endswith(".md") and frag.lower() not in anchors(tpath):
            bad.append(f"anchor not found: {url}")
    return bad


_tracked = None


def ignored(path):
    """True when git ignores the file (anything matched by .gitignore is local-only)."""
    global _tracked
    rel = os.path.relpath(path, ROOT)
    if rel.startswith(".."):
        return False
    if _tracked is None:
        out = subprocess.run(
            ["git", "-C", ROOT, "ls-files", "--cached", "--others", "--exclude-standard"],
            capture_output=True, text=True, check=True).stdout
        _tracked = set(out.splitlines())
    return rel not in _tracked


def has_files(directory):
    """True when the directory holds at least one file git does not ignore."""
    rel = os.path.relpath(directory, ROOT)
    if rel.startswith(".."):
        return True
    ignored(directory)  # loads the file list
    prefix = rel + os.sep
    return any(f.startswith(prefix) for f in _tracked)


def main(argv):
    include_archive = "--include-archive" in argv
    paths = [a for a in argv if not a.startswith("--")] or [ROOT]
    files = []
    for p in paths:
        p = os.path.abspath(p)
        if os.path.isfile(p):
            files.append(p)
            continue
        if "books-archive" in os.path.relpath(p, ROOT).split(os.sep):
            include_archive = True
        for dp, dn, fn in os.walk(p):
            dn[:] = [d for d in dn if d not in SKIP_DIRS and has_files(os.path.join(dp, d))
                     and (include_archive or d != "books-archive")]
            files += [os.path.join(dp, f) for f in fn if f.endswith(TEXT_EXT)]
    files = [f for f in files if not ignored(f)]
    broken = 0
    for f in sorted(files):
        for b in check_file(f):
            broken += 1
            print(f"{os.path.relpath(f, ROOT)}: {b}")
    print(f"{len(files)} files checked, {broken} broken links", file=sys.stderr)
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
