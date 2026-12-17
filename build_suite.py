#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEEP = {".git", "build_suite.py"}
SOURCES = [
    ("dwaar-secrets", "https://github.com/manikanta620/dwaar-secrets-benchmark", "d7cc300f5727f50e96ca03eb73241e19025e9a56", r"SEC\d{5}"),
    ("dwaar-iac", "https://github.com/manikanta620/dwaar-iac-benchmark", "f0853fb6901819b98194784d4227bcfa4d460567", r"IAC\d{5}"),
    ("dwaar-ci-workflow", "https://github.com/manikanta620/dwaar-ci-workflow-benchmark", "08dc10da86b9ca4c49fa3f7c4255d8fc1d2b8e92", r"ZIZ\d{5}"),
    ("dwaar-model-files", "https://github.com/manikanta620/dwaar-model-files-benchmark", "d349a72eea8e5cd1627c40f5d67e3723d016a51d", r"MDL\d{5}"),
    ("dwaar-ai-code", "https://github.com/manikanta620/dwaar-ai-code-benchmark", "61c5afe93756004ad3b658f2e02ee52845ca11d9", r"AIC\d{5}"),
    ("dwaar-skills", "https://github.com/manikanta620/dwaar-skills-benchmark", "84791889a1272eb50c51cc5d8343ddc2b6c6a084", r"SKL\d{5}"),
    ("dwaar-licenses", "https://github.com/manikanta620/dwaar-licenses-benchmark", "949a4a246584a608db61fddf6d5d5ff8fe9d5e38", r"LIC\d{5}"),
    ("dwaar-crypto-assets", "https://github.com/manikanta620/dwaar-crypto-assets-benchmark", "cdbc64c7b39ff584a945c2ee35c8d65e827da175", r"CRY\d{5}"),
    ("dwaar-privacy", "https://github.com/manikanta620/dwaar-privacy-benchmark", "cd2e8ce135ca2429359a775f60e80d9a245521be", r"PRV\d{5}"),
    ("dwaar-code-quality", "https://github.com/manikanta620/dwaar-code-quality-benchmark", "25f8ce4396ac5a8dc6c4bf2b923d4487042c0e2a", r"CQ\d{5}"),
]


def stays_at_root(path: str) -> bool:
    return path.split("/", 1)[0].startswith(".")


def clear(output: Path) -> None:
    for entry in output.iterdir():
        if entry.name in KEEP:
            continue
        if entry.is_dir() and not entry.is_symlink():
            shutil.rmtree(entry)
        else:
            entry.unlink()


def copy_source(name: str, repository: str, commit: str, case_pattern: str, sources: Path, output: Path,
                owners: dict[str, str]) -> dict:
    directory = sources / repository.rstrip("/").rsplit("/", 1)[1]
    subprocess.run(["git", "-C", str(directory), "cat-file", "-e", commit + "^{commit}"], check=True)
    archive = subprocess.Popen(["git", "-C", str(directory), "archive", "--format=tar", commit], stdout=subprocess.PIPE)
    root_files, files = [], 0
    with tarfile.open(fileobj=archive.stdout, mode="r|") as tar:
        for member in tar:
            if member.isdir():
                continue
            original = member.name
            if stays_at_root(original):
                if not re.search(case_pattern, original):
                    sys.exit(f"{name}: root file {original} has no case id matching {case_pattern}")
                root_files.append(original)
                destination = original
            else:
                destination = f"{name}/{original}"
            if destination in owners:
                sys.exit(f"{destination}: claimed by {owners[destination]} and {name}")
            owners[destination] = name
            member.name = destination
            tar.extract(member, path=output, filter="tar")
            files += 1
    if archive.wait() != 0:
        sys.exit(f"{name}: git archive {commit} failed")
    return {"name": name, "repo": repository, "commit": commit, "folder": name + "/", "case_pattern": case_pattern,
            "files": files, "root_files": sorted(root_files)}


def main() -> None:
    parser = argparse.ArgumentParser(description="Rebuild the Dwaar accuracy suite from the pinned benchmark repos")
    parser.add_argument("--sources", default=str(HERE.parent), help="folder holding the benchmark checkouts")
    parser.add_argument("--output", default=str(HERE), help="folder to rebuild")
    arguments = parser.parse_args()
    sources, output = Path(arguments.sources).resolve(), Path(arguments.output).resolve()
    output.mkdir(parents=True, exist_ok=True)
    clear(output)
    owners: dict[str, str] = {}
    entries = [copy_source(*source, sources, output, owners) for source in SOURCES]
    (output / "SOURCES.json").write_text(json.dumps({"sources": entries}, indent=2) + "\n")
    for entry in entries:
        print(f"{entry['name']}: {entry['files']} files from {entry['commit'][:8]}, {len(entry['root_files'])} at the root")


if __name__ == "__main__":
    main()
