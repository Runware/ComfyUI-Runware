"""Fails unless every requirement in pyproject.toml and requirements.txt names a
package from .github/allowed-dependencies.txt, written in a plain form that pip
reads the same way this script does.

Both files decide what installs on the machines of the people who use the node
pack, so a new dependency goes through a change to the allowlist under .github/.
Anything outside the plain form fails instead of being interpreted here: URLs,
paths, options, variables, inline comments, line continuations, encoding
declarations and dynamic dependencies.
"""

import re
import sys
import tomllib
from pathlib import Path

# PEP 440, epoch (1!), local label (+vendor.1) and the spellings it normalizes
# (v1.0, 1.0-1, 1.0_rc1) included.
VERSION = r"v?[0-9][0-9A-Za-z.*+!_-]*"
SPECIFIER = rf"\s*(?:===|==|!=|~=|<=|>=|<|>)\s*{VERSION}"
MARKER_VARIABLE = (
    r"(?:python_version|python_full_version|os_name|sys_platform|platform_release"
    r"|platform_system|platform_version|platform_machine|platform_python_implementation"
    r"|implementation_name|implementation_version|extra)"
)
# Quoted values have no spaces: pip splits a line on whitespace and reads any
# token that starts with - as an option, inside quotes or not.
MARKER_ATOM = (
    rf"{MARKER_VARIABLE}\s*(?:===|==|!=|~=|<=|>=|<|>|not in|in)\s*"
    r"(?:\"[A-Za-z0-9._*+!-]*\"|'[A-Za-z0-9._*+!-]*')"
)
MARKER = rf"{MARKER_ATOM}(?:\s+(?:and|or)\s+{MARKER_ATOM})*"
# Starts and ends with a letter or a digit, so an extra cannot read as an option.
NAME = r"[A-Za-z0-9](?:[A-Za-z0-9._-]*[A-Za-z0-9])?"
# A name, optional [extras], optional version specifiers and an optional marker.
REQUIREMENT = re.compile(
    rf"(?P<name>{NAME})"
    rf"(?:\s*\[\s*{NAME}(?:\s*,\s*{NAME})*\s*\])?"
    rf"(?:{SPECIFIER}(?:\s*,{SPECIFIER})*)?"
    rf"(?:\s*;\s*{MARKER})?\s*",
    re.ASCII,
)
# PEP 263, which pip honors in a requirements file.
CODING = re.compile(r"coding[:=]")


def normalize(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def check(requirement: object, source: str, allowed: set[str]) -> list[str]:
    match = REQUIREMENT.fullmatch(requirement) if isinstance(requirement, str) else None
    if not match:
        return [f"{source}: {requirement!r} is not a plain requirement"]
    name = normalize(match.group("name"))
    if name not in allowed:
        return [f"{source}: {name} is not in .github/allowed-dependencies.txt"]
    return []


def check_requirements_txt(allowed: set[str]) -> list[str]:
    try:
        text = Path("requirements.txt").read_bytes().decode("ascii")
    except UnicodeDecodeError:
        return ["requirements.txt: only ASCII is allowed"]
    errors = []
    for number, line in enumerate(text.splitlines(), 1):
        source = f"requirements.txt:{number}"
        line = line.strip()
        if not line:
            continue
        if line.startswith("#"):
            if CODING.search(line):
                errors.append(f"{source}: encoding declarations are not allowed")
            continue
        errors += check(line, source, allowed)
    return errors


def check_pyproject(allowed: set[str]) -> list[str]:
    pyproject = tomllib.loads(Path("pyproject.toml").read_text(encoding="utf-8"))
    project = pyproject.get("project", {})
    errors = []
    dynamic = {"dependencies", "optional-dependencies"} & set(project.get("dynamic", []))
    for field in sorted(dynamic):
        errors.append(f"pyproject.toml: dynamic {field} are not allowed")

    lists = {
        "build-system.requires": pyproject.get("build-system", {}).get("requires", []),
        "dependencies": project.get("dependencies", []),
    }
    for group, requirements in project.get("optional-dependencies", {}).items():
        lists[f"optional-dependencies.{group}"] = requirements
    for group, requirements in pyproject.get("dependency-groups", {}).items():
        lists[f"dependency-groups.{group}"] = requirements
    for field, requirements in lists.items():
        for requirement in requirements:
            errors += check(requirement, f"pyproject.toml {field}", allowed)
    return errors


def main() -> int:
    allowed = {
        normalize(line.strip())
        for line in Path(".github/allowed-dependencies.txt").read_text().splitlines()
        if line.strip() and not line.startswith("#")
    }
    errors = check_requirements_txt(allowed) + check_pyproject(allowed)
    for error in errors:
        print(f"::error::{error}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
