#!/usr/bin/env python3
"""Busca secretos y datos sensibles en los archivos versionables de la base.

  python scripts/scan_secrets.py          # revisa todo menos restricted/ y lo ignorado
  python scripts/scan_secrets.py --staged # solo lo que está en el área de staging de git

Es una red de seguridad, no un sustituto de la revisión humana antes de cada commit.
Para permitir una línea concreta que es un falso positivo, agrega al final `<!-- scan-ok: motivo -->`.
"""
import argparse, os, re, subprocess, sys

PATTERNS = [
    ("jwt", re.compile(r"eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{5,}")),
    ("bearer", re.compile(r"Bearer\s+[A-Za-z0-9._~+/-]{20,}")),
    ("github-token", re.compile(r"\b(ghp|gho|ghs|github_pat)_[A-Za-z0-9_]{20,}")),
    ("aws-key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("api-key", re.compile(r"\b(sk|pk|rk)[-_](live|test|proj)?[-_]?[A-Za-z0-9]{20,}")),
    ("atlassian-token", re.compile(r"\bATATT[A-Za-z0-9_-]{20,}")),
    ("private-key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("password-assign", re.compile(r"(?i)\b(password|passwd|contrase(ñ|n)a|pwd)\s*[:=]\s*[\"']?(?!<|\$\{|cambiar|\*{3}|‹|xxx|example|ejemplo)[^\s\"'`|]{4,}")),
    ("clabe", re.compile(r"\b\d{18}\b")),
    ("card", re.compile(r"(?<![\d-])\d{4}([ -]?)\d{4}\1\d{4}\1\d{3,4}(?![\d-])")),
    ("email", re.compile(r"\b[A-Za-z0-9._%+-]+@(?!example\.(com|org)\b)[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
    ("phone-mx", re.compile(r"(?<![\d.])(\+?52[ -]?)?\(?\d{2,3}\)?[ -]\d{3,4}[ -]\d{4}(?!\d)")),
]
SKIP_DIRS = {".git", "restricted", "node_modules", "__pycache__"}
SKIP_FILES = {"sources.local.json", "source-manifest.json", ".env"}
TEXT_EXT = (".md", ".json", ".py", ".txt", ".yml", ".yaml", ".example", ".gitignore")
SELF = {"scripts/scan_secrets.py"}


def luhn(num):
    d = [int(c) for c in re.sub(r"\D", "", num)][::-1]
    return sum(x if i % 2 == 0 else (x * 2 - 9 if x * 2 > 9 else x * 2) for i, x in enumerate(d)) % 10 == 0


def scan_text(relpath, text):
    hits = []
    for i, line in enumerate(text.splitlines(), 1):
        if "scan-ok:" in line:
            continue
        for kind, rx in PATTERNS:
            for m in rx.finditer(line):
                if kind == "card" and not luhn(m.group(0)):
                    continue
                hits.append((relpath, i, kind))
                break
    return hits


def scan(root, files=None):
    hits = []
    if files is None:
        files = []
        for dp, dn, fn in os.walk(root):
            dn[:] = [d for d in dn if d not in SKIP_DIRS]
            for f in fn:
                if f in SKIP_FILES or not f.endswith(TEXT_EXT):
                    continue
                files.append(os.path.relpath(os.path.join(dp, f), root).replace("\\", "/"))
    for r in files:
        if r in SELF or r.split("/")[0] in SKIP_DIRS:
            continue
        p = os.path.join(root, r)
        if not os.path.isfile(p):
            continue
        try:
            hits += scan_text(r, open(p, encoding="utf-8").read())
        except UnicodeDecodeError:
            continue
    return hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--staged", action="store_true")
    a = ap.parse_args()
    root = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    files = None
    if a.staged:
        out = subprocess.run(["git", "diff", "--cached", "--name-only", "--diff-filter=ACM"], cwd=root,
                             capture_output=True, text=True, check=True).stdout
        files = [l for l in out.splitlines() if l]
    hits = scan(root, files)
    for f, line, kind in hits:
        print(f"{f}:{line}: posible {kind}")
    print(f"{len(hits)} coincidencia(s)")
    sys.exit(1 if hits else 0)


if __name__ == "__main__":
    main()
