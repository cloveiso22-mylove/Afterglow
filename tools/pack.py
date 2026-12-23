"""Build and verify Afterglow.txt with Python 3 and PyYAML.

Edit the two files in afterglow/ first. From the repository root, run
python tools/pack.py --build to write the bundle. Without --build, validate the
sources and compare any existing local bundle.
"""

import argparse
import json
from pathlib import Path
import re
import sys

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "afterglow"
OUTPUT = ROOT / "Afterglow.txt"
NAMES = ("skill.yaml", "SKILL.md")
HEADER = """Afterglow · Meta Muse · v1
This bundle contains two files. Install only at the user's explicit request.
Save the exact text between each matching pair of markers under the indicated filename.
Keep the final newline. Exclude the markers and this header. If either block is incomplete,
stop and report the missing content. Never save the entire bundle as SKILL.md.
"""


def require(condition, problem):
    if not condition:
        raise ValueError(problem)


def read_sources():
    files = {}
    for name in NAMES:
        path = SKILL / name
        require(path.is_file() and not path.is_symlink(), f"Missing or unsafe source: {name}")
        data = path.read_bytes()
        require(data.endswith(b"\n") and b"\r" not in data, f"Use LF with final newline: {name}")
        files[name] = data.decode("utf-8")
        require("<<<" not in files[name], f"Reserved delimiter in {name}")
    return files


def validate(files):
    manifest = yaml.safe_load(files["skill.yaml"])
    require(isinstance(manifest, dict) and set(manifest) == {
        "name", "title", "description", "category", "include_in_prompt"
    }, "Unexpected skill.yaml keys")
    require(manifest["name"] == SKILL.name and manifest["title"] == "Afterglow", "Name mismatch")
    require(manifest["include_in_prompt"] is True, "Use the YAML boolean true")
    for key in ("category", "description"):
        require(isinstance(manifest[key], str) and manifest[key].strip(), f"Missing {key}")
    body = files["SKILL.md"]
    head = re.match(r"^---\n(.+?)\n---\n", body, re.S)
    require(head and yaml.safe_load(head[1]) == {k: manifest[k] for k in ("name", "description")},
            "Front matter differs from skill.yaml")
    blocks = re.findall(r"^```json\n(.+?)\n```$", body, re.S | re.M)
    require(len(blocks) == 1, "Expected a single state template")
    state = json.loads(blocks[0])
    require(state["version"] == 1 and state["mode"] == "chat", "Unexpected initial mode")
    for key in ("destination", "job", "trial", "startAt", "schedule", "timezone", "quiet"):
        require(state[key] is None, f"Do not ship a preset {key}")
    for key in ("pending", "seen", "sources", "care", "exclude", "interests"):
        require(state[key] == [], f"Do not ship personal entries in {key}")
    require(state["sharing"]["search"] is False, "Search must be opt-in")
    task = re.findall(r"^```text\n(.+?)\n```$", body, re.S | re.M)
    require(len(task) == 1 and "custom-skills/afterglow/SKILL.md" in task[0]
            and "afterglow-data/state.json" in task[0], "Task points at unexpected files")


def build(files):
    text = HEADER
    for name in NAMES:
        text += f"\n<<<BEGIN {name}>>>\n{files[name]}<<<END {name}>>>\n"
    return text.encode("utf-8")


def verify_local_bundle(expected):
    require(not OUTPUT.is_symlink(), "Unexpected symlink for Afterglow.txt")
    if not OUTPUT.exists():
        return "in-memory bundle"
    require(OUTPUT.read_bytes() == expected, "Stale Afterglow.txt. Run tools/pack.py --build")
    return "local Afterglow.txt"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="update Afterglow.txt")
    args = parser.parse_args()
    files = read_sources()
    validate(files)
    expected = build(files)
    if args.build:
        require(not OUTPUT.is_symlink(), "Refusing to overwrite a symlink")
        OUTPUT.write_bytes(expected)
    verified = verify_local_bundle(expected)
    print(f"OK: two sources, metadata, state, task paths, {verified} ({len(expected)} bytes)")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, yaml.YAMLError) as error:
        sys.exit(str(error))
