"""Fails when pyproject.toml or requirements.txt names a package outside
.github/allowed-dependencies.txt, or installs one from anywhere but PyPI.

Both files decide what installs on the machines of the people who use the node
pack, so a new dependency goes through a change to the allowlist under .github/.
"""

import re
import sys
import tomllib
from pathlib import Path

NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")


def normalize(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def check(requirement: str, source: str, allowed: set[str]) -> list[str]:
    match = NAME.match(requirement.strip())
    if not match:
        return [f"{source}: no package name in {requirement!r}"]
    errors = []
    name = normalize(match.group())
    if name not in allowed:
        errors.append(f"{source}: {name} is not in .github/allowed-dependencies.txt")
    # A direct reference ("name @ url"), a URL or a path ("pillow/other", which pip
    # installs as a local project) installs from outside PyPI.
    spec = requirement.split(";")[0]
    if "@" in spec or "://" in requirement or "/" in spec or "\\" in spec:
        errors.append(f"{source}: {requirement!r} installs from a URL or a path, not from PyPI")
    return errors


def main() -> int:
    allowed = {
        normalize(line.strip())
        for line in Path(".github/allowed-dependencies.txt").read_text().splitlines()
        if line.strip() and not line.startswith("#")
    }
    errors = []

    for number, line in enumerate(Path("requirements.txt").read_text().splitlines(), 1):
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
        source = f"requirements.txt:{number}"
        # Options, on their own line (--index-url, -r) or after a name (--editable),
        # change where packages come from. pip also expands ${VAR} in this file, so
        # the name it installs can differ from the one read here.
        if "$" in line or any(token.startswith("-") for token in line.split()):
            errors.append(f"{source}: {line!r} has an option or a variable, which is not allowed")
            continue
        errors += check(line, source, allowed)

    pyproject = tomllib.loads(Path("pyproject.toml").read_text())
    # pip installs these to build the project, before any of the rest.
    for requirement in pyproject.get("build-system", {}).get("requires", []):
        errors += check(requirement, "pyproject.toml build-system.requires", allowed)

    project = pyproject.get("project", {})
    for requirement in project.get("dependencies", []):
        errors += check(requirement, "pyproject.toml dependencies", allowed)
    for group, requirements in project.get("optional-dependencies", {}).items():
        for requirement in requirements:
            errors += check(requirement, f"pyproject.toml optional-dependencies.{group}", allowed)

    for error in errors:
        print(f"::error::{error}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
