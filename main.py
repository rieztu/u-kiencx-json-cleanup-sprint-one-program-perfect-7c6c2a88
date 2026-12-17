#!/usr/bin/env python3
"""JSON cleanup: first record per id, sorted by numeric id.

Reads a JSON array of objects from stdin. When several records share
an ``id`` only the first one in input order survives, with all of its
fields untouched. Survivors are written to stdout as one JSON array,
ordered by ascending numeric ``id`` so negative ids come before zero
and positive ones. An empty input array yields ``[]``.
"""

import json
import sys


def main() -> None:
    raw = sys.stdin.read()
    # Valid input is a JSON array; a blank stream is treated as the
    # empty array so the program still emits well-formed JSON.
    records = json.loads(raw) if raw.strip() else []

    # One linear pass: dict lookup per record, so dedupe is O(n).
    # Python ints are exact, so ids at the safe-integer extremes
    # compare and sort without any floating-point rounding.
    first_by_id = {}
    for record in records:
        # setdefault keeps the earliest record seen for each id and
        # silently drops later duplicates, whatever data they carry.
        first_by_id.setdefault(record["id"], record)

    # The only super-linear step is this sort of the survivors.
    ordered = sorted(first_by_id.values(), key=lambda record: record["id"])

    # Compact separators keep the output small; field order and every
    # value from the surviving records are preserved as parsed.
    text = json.dumps(ordered, ensure_ascii=False, separators=(",", ":"))
    sys.stdout.write(text + "\n")


if __name__ == "__main__":
    main()
