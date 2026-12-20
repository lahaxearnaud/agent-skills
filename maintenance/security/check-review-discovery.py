#!/usr/bin/env python3
"""Smoke-check the literal rg commands in the repository's synthetic review guides.

Run from any directory: python3 maintenance/security/check-review-discovery.py
Requires Python 3 and ripgrep. Never runs the examples or searches a target.
A match in a controlled example is informational, not a test failure.
"""
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
PREFIX = [
    "rg", "-l", "-i", "--hidden", "-g", "!.git/**", "-g", "!vendor/**",
    "-g", "!node_modules/**", "-g", "!dist/**",
]
RECIPE = re.compile(
    r"^### ([a-z0-9-]+)\n\n.*?"
    r"\*\*Find:\*\* *\n" 
    r"```bash\n([^\n]+)\n```\n\n"
    r"\*\*Suspicious fragment \(candidate\):\*\*\n"
    r"```text\n(.*?)\n```\n\n"
    r"\*\*Contrast / control to verify:\*\*\n"
    r"```text\n(.*?)\n```",
    re.MULTILINE | re.DOTALL,
)


def main():
    if not shutil.which("rg"):
        raise SystemExit("ripgrep required")
    total = controls_matched = 0
    guides = sorted(ROOT.glob("skills/security/*-review/references/detection-playbook.md"))
    skills = sorted(ROOT.glob("skills/security/*-review/SKILL.md"))
    if not guides or len(guides) != len(skills):
        raise SystemExit("missing detection guide for at least one review skill")
    with tempfile.TemporaryDirectory() as work:
        fixture = Path(work) / "fixture.txt"
        for guide in guides:
            body = guide.read_text(encoding="utf-8")
            recipes = RECIPE.findall(body)
            declared = re.findall(r"^### ([a-z0-9-]+)$", body, re.MULTILINE)
            if not recipes or [x[0] for x in recipes] != declared or len(set(declared)) != len(declared):
                raise SystemExit(f"missing/malformed/duplicate recipe: {guide}")
            for mechanism, command, suspect, control in recipes:
                argv = shlex.split(command)
                if argv[:-2] != PREFIX or argv[-1] != "." or argv[-2].startswith("-"):
                    raise SystemExit(f"unexpected search form: {guide}#{mechanism}")
                # No shell; only the validated rg argument list in an isolated directory.
                fixture.write_text(suspect, encoding="utf-8")
                result = subprocess.run(argv, cwd=work, text=True, capture_output=True, timeout=10)
                if result.returncode != 0 or "fixture.txt" not in [Path(line).name for line in result.stdout.splitlines()]:
                    raise SystemExit(f"{guide}#{mechanism}: missed suspect or invalid regex: {result.stderr}")
                fixture.write_text(control, encoding="utf-8")
                contrast = subprocess.run(argv, cwd=work, text=True, capture_output=True, timeout=10)
                if contrast.returncode not in (0, 1):
                    raise SystemExit(f"{guide}#{mechanism}: regex error: {contrast.stderr}")
                controls_matched += contrast.returncode == 0
                total += 1
    print(f"{len(guides)} guides, {total}/{total} suspicious snippets found; "
          f"{controls_matched}/{total} control snippets also matched (expected leads, not findings).")


if __name__ == "__main__":
    main()
