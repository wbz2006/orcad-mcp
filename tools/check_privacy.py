"""Inspect public text inputs; report locations without echoing sensitive values."""

import argparse
from pathlib import Path
import re
import subprocess

import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from paths import ROOT

RULES = {
    "personal email": re.compile(r"[\w.+-]+@(?![\w.-]*users\.noreply\.github\.com\b)[\w.-]+\.[A-Za-z]{2,}"),
    "Windows home directory": re.compile(r"[A-Za-z]:[\\/]+Users[\\/]+(?!Public\b|Default\b|<)[^\\/\s<>\"']+", re.I),
    "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "access token": re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-(?:proj-|ant-)?[A-Za-z0-9_-]{20,}|AKIA[A-Z0-9]{16}"),
    "personal signature": re.compile(r"(?:姓名|班级)\s*[:：]\s*[^\s_\"'{}<>]+"),
}


def findings(content: str, private_terms: list[str]) -> list[tuple[int, str]]:
    results = []
    for number, line in enumerate(content.splitlines(), 1):
        for name, pattern in RULES.items():
            if pattern.search(line):
                results.append((number, name))
        if any(term in line for term in private_terms):
            results.append((number, "local private term"))
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--staged", action="store_true", help="Read Git index contents instead of working files")
    parser.add_argument("--private-terms", type=Path, help="Local UTF-8 file with one name, class, or private term per line")
    args = parser.parse_args()
    terms = args.private_terms.read_text(encoding="utf-8").splitlines() if args.private_terms else []
    terms = [term.strip() for term in terms if term.strip()]
    command = ["git", "ls-files", "-z", "--cached"]
    if not args.staged:
        command.extend(["--others", "--exclude-standard"])
    names = subprocess.check_output(command, cwd=ROOT).decode("utf-8").split("\0")
    count = 0
    for name in sorted(set(names) - {""}):
        if args.staged:
            data = subprocess.check_output(["git", "show", f":{name}"], cwd=ROOT)
        else:
            path = Path(ROOT) / name
            if not path.is_file():
                continue
            data = path.read_bytes()
        if b"\0" in data:
            continue
        for line, kind in findings(data.decode("utf-8", errors="replace"), terms):
            print(f"{name}:{line}: {kind}")
            count += 1
    print(f"Privacy check: {count} finding(s)")
    return 1 if count else 0


if __name__ == "__main__":
    raise SystemExit(main())
