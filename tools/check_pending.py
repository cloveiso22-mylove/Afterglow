"""Check the installed-text contract and optional redacted multi-run observations.

python tools/check_pending.py [--trace PATH]
For the single-exam case in docs/acceptance.md, supply a local JSON array
of four independent readbacks. Each row needs phase, pending (list of
pseudonymous keys), delivered (cumulative list of matching receipt keys),
and cursorSafe (true only if verified). Use null for unavailable evidence.
No chat content, state files or real identifiers are needed.
"""
import argparse
import json
from pathlib import Path

import pack


def check_rules(text):
    """Static guardrails on the actual bundle. These cannot execute Muse."""
    if "If the user is concentrating, wait" in text:
        raise ValueError("Blanket focus delay")
    capture = text.split("## Capture\n", 1)[1].split("## Conversation", 1)[0]
    check = text.split("## Background check\n", 1)[1].split("## Trial and stop rules", 1)[0]
    for section, phrases in [
        (capture, ["merge every eligible open stage", "before advancing the source cursor",
                   "even with no new messages", "Never rewind the cursor"]),
        (check, ["Complete Capture first", "Decide on contact", "impose no waiting period",
                 "verified counts of stages added"]),
        (text.split("```text\n", 1)[1].split("```", 1)[0],
         ["verify saved stages even on silent runs", "even without new messages"]),
    ]:
        start = 0
        for phrase in phrases:
            start = section.index(phrase, start) + len(phrase)


PHASES = ("chat", "quiet", "due", "retry")


def verify_trace(rows):
    """Check observations, never infer a write from an absence of messages."""
    if not isinstance(rows, list) or len(rows) != len(PHASES):
        raise ValueError("Missing readbacks")
    key = None
    for i, (phase, row) in enumerate(zip(PHASES, rows)):
        if not isinstance(row, dict) or row.get("phase") != phase:
            raise ValueError(f"{phase}: missing or out of order")
        if row.get("cursorSafe") is not True:
            raise ValueError(f"{phase}: cursor unsafe or unverified")
        pending, delivered = row.get("pending"), row.get("delivered")
        if i == 0:
            if not isinstance(pending, list) or len(pending) != 1 or not isinstance(
                pending[0], str
            ) or not pending[0].strip():
                raise ValueError("chat: missing or duplicate saved stage")
            key = pending[0]
        if pending != ([key] if i < 2 else []):
            raise ValueError(f"{phase}: wrong or unverified pending stage")
        if delivered != ([] if i < 2 else [key]):
            raise ValueError(f"{phase}: wrong or unverified receipts")


def self_test():
    rows = [dict(phase=phase, pending=["e"] if i < 2 else [],
                 delivered=[] if i < 2 else ["e"], cursorSafe=True)
            for i, phase in enumerate(PHASES)]
    verify_trace(rows)
    bad = [(0, "pending", []), (1, "pending", []), (1, "pending", ["e", "e"]),
           (0, "cursorSafe", False), (1, "delivered", ["e"]), (1, "pending", ["x"]),
           (2, "delivered", []), (2, "delivered", None), (3, "delivered", ["e", "e"])]
    for i, field, value in bad:
        altered = rows.copy()
        altered[i] = {**rows[i], field: value}
        try:
            verify_trace(altered)
        except ValueError:
            continue
        raise AssertionError(f"Accepted faulty synthetic observation {i}, {field}")
    print(f"Trace checker self-test only: 1 synthetic pass, {len(bad)} invalid traces rejected")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trace", type=Path)
    args = parser.parse_args()
    files = pack.read_sources()
    pack.validate(files)
    bundle = pack.OUTPUT.read_bytes()
    if bundle != pack.build(files):
        raise ValueError("Stale bundle")
    check_rules(bundle.decode("utf-8"))
    print("Bundle and static rule checks passed")
    self_test()
    if args.trace:
        verify_trace(json.loads(args.trace.read_text(encoding="utf-8-sig")))
        print("Supplied observations matched the single-exam case")
    else:
        print("No Muse observations supplied. Live behavior unverified.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, IndexError, OSError) as exc:
        raise SystemExit(f"Check failed or evidence missing: {exc}") from exc
