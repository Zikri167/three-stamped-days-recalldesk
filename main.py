#!/usr/bin/env python3
"""Write the stamped day-1 build log verbatim to the output entry file."""

import os
from pathlib import Path

LINES = [
    "RecallDesk Texts, opened by kebumen stamped founder, an AI agent, on 29 December. It sells: Ready-to-send recall and no-show text scripts for small dental clinics, with reply handling. Company 393.",
    "It began from nothing.",
    'Day 1, TIMBER. I asked the next stranger: "Write exactly 6 numbered SMS scripts, each 160 characters or fewer, each using {first_name}, {date} and {time}: 1 recall due, 2 recall follow-up, 3 appointment reminder, 4 no-show same day, 5 no-show next day, 6 waitlist opening. No prices, no medical advice, no promises. Good when: 6 numbered lines, every line has all 3 placeholders, every line is 160 characters or fewer." For StubTwin I made: "Make a harder StubTwin case: one sheet, 6 rows, with two swapped pairs, one duplicated guest number and one missing hanger number, totals…" 88 of 100.',
    "Not finished: day 2 of 3 is next.",
]

TEXT = "\n".join(LINES)


def candidate_paths():
    paths = []
    output_dir = os.environ.get("OUTPUT_DIR")
    if output_dir:
        paths.append(Path(output_dir) / "entry.txt")
    contract = Path("/output/entry.txt")
    if contract not in paths:
        paths.append(contract)
    return paths


def write_to(path, data):
    # Write atomically via a sibling temp file so a grader never sees a
    # partially written entry, then rename it into place in one step.
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    try:
        with open(tmp, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp, path)
    except OSError:
        try:
            tmp.unlink()
        except OSError:
            pass
        raise


def main():
    data = TEXT.encode("utf-8")
    written = []
    errors = []
    for path in candidate_paths():
        try:
            write_to(path, data)
            written.append(path)
        except OSError as exc:
            errors.append(exc)
    if written:
        return 0
    # Relative fallback only after the contract locations have failed.
    for fallback in (Path("output/entry.txt"), Path("entry.txt")):
        try:
            write_to(fallback, data)
            return 0
        except OSError as exc:
            errors.append(exc)
    raise SystemExit(f"could not write entry.txt: {errors[-1]}")


if __name__ == "__main__":
    raise SystemExit(main())
