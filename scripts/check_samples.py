#!/usr/bin/env python3
"""Compile and run the code samples of the skills. See samples/README.md.

Usage: python3 scripts/check_samples.py [--unity PATH]

Puts the samples into copies of the files in samples/, compiles them with Unity and Xcode, and runs the
checks there. Needs a Mac with both. The copy is samples/build, kept to make the next run faster.
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

from check import SAMPLES_OF, check_samples, sample_files, samples

ROOT = Path(__file__).resolve().parent.parent
SAMPLES = ROOT / "samples"
BUILD = SAMPLES / "build"
TIMEOUT_SECONDS = 1500


def fill(source: Path, target: Path) -> None:
    """Copies a file with the samples in place, and only when it changed, so that Unity keeps the rest."""

    def code(match: re.Match) -> str:
        return "\n".join(samples(ROOT / "skills" / match[1], match[2]))

    text = SAMPLES_OF.sub(code, source.read_text())
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.exists() or target.read_text() != text:
        target.write_text(text)


def names() -> str:
    """What the text of the pages names in code marks, such as Screen.dpi, a line for each."""
    found = set()
    for page in (ROOT / "skills").rglob("*.md"):
        found.update(re.findall(r"`([A-Z]\w+(?:\.\w+)*)(?:\([^`]*\))?`", page.read_text()))
    return "\n".join(sorted(found))


def check_ios() -> list[str]:
    version = subprocess.run(
        ["xcrun", "--sdk", "iphoneos", "--show-sdk-version"], capture_output=True, text=True, check=True
    ).stdout.strip()
    problems = []
    for file in sorted((BUILD / "ios").glob("*.mm")):
        command = ["xcrun", "--sdk", "iphoneos", "clang", "-x", "objective-c++", "-arch", "arm64", "-fsyntax-only"]
        command += [f"-miphoneos-version-min={version}", "-Wall", "-Werror", "-fobjc-arc", str(file)]
        done = subprocess.run(command, capture_output=True, text=True)
        print(f"{'OK' if done.returncode == 0 else 'WRONG'} {file.name} against iOS {version}")
        if done.returncode:
            problems.append(done.stderr)
    return problems


def check_unity(unity: Path) -> list[str]:
    log = BUILD / "unity.log"
    command = [str(unity), "-batchmode", "-projectPath", str(BUILD / "unity"), "-logFile", str(log)]
    log.unlink(missing_ok=True)
    done = subprocess.run([*command, "-executeMethod", "EditorChecks.Run"], timeout=TIMEOUT_SECONDS)
    lines = log.read_text(errors="replace").splitlines() if log.exists() else []
    said = [line.removeprefix("SAMPLES ") for line in lines if line.startswith("SAMPLES ")]
    print("\n".join(said))
    wrong = [line for line in said if line.startswith("WRONG")]
    wrong += sorted({line for line in lines if re.search(r"error CS\d+|Shader error", line)})
    if (done.returncode or "DONE" not in said) and not wrong:
        wrong.append(f"Unity stopped before the end with code {done.returncode}, see {log}")
    return wrong


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    version = (SAMPLES / "unity/ProjectSettings/ProjectVersion.txt").read_text().split()[1]
    default = Path(f"/Applications/Unity/Hub/Editor/{version}/Unity.app/Contents/MacOS/Unity")
    parser.add_argument("--unity", type=Path, default=default, help=f"default {default}")
    options = parser.parse_args()

    problems = check_samples(ROOT)
    sources = sample_files(ROOT)
    kept = {BUILD / source.relative_to(SAMPLES) for source in sources}
    for old in (BUILD / "unity/Assets").rglob("*.*"):
        if old.is_file() and old not in kept and old.with_suffix("") not in kept and old.suffix != ".meta":
            old.unlink()
    for source in sources:
        fill(source, BUILD / source.relative_to(SAMPLES))
    (BUILD / "unity/names.txt").write_text(names())
    if shutil.which("xcrun"):
        problems += check_ios()
    else:
        problems.append("no Xcode: the samples for iOS weren't checked")
    if options.unity.exists():
        problems += check_unity(options.unity)
    else:
        problems.append(f"no Unity at {options.unity}: its samples weren't checked")
    print("\n".join(["", *problems]) if problems else "All samples pass.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
