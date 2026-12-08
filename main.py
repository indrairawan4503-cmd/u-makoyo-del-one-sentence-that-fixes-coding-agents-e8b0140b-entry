#!/usr/bin/env python3
"""Variant C: SILENT REGRESSION / UNCONFIRMED CLAIM.

Sentence (v8, final -- revised by edit after the v5 first write):
The agent asserts "no regression" without evidence; the loop closes by
running the affected tests, quoting the result, and stating exactly
which behaviour remains unconfirmed when a test cannot run.
See NOTES.md for the full v1..v8 history.
"""
import os

SENTENCE = (
    "Never claim 'no regression' without running the affected tests "
    "and quoting the result; if a test cannot run, state exactly "
    "which behaviour remains unconfirmed."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    # Best-effort local copy; must never crash a read-only grader run.
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except Exception:
        pass


if __name__ == "__main__":
    main()
