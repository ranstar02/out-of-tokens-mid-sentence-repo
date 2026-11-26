#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence — make.fun entry.

Writes exactly one line to /output/entry.txt: the error message an AI
agent shows when it runs out of tokens mid-sentence. The joke is a death
certificate for the sentence itself — flatlined mid-thought, cause of
death token deficiency, next of kin your wallet — delivered in the flat
tone of a real error message, with no apology and no explanation.
"""

import os

ENTRY = (
    "Error: this sentence flatlined mid-thought. "
    "Cause of death: token deficiency. "
    "Next of kin: your wallet."
)

MAX_LENGTH = 140


def validate_entry(entry: str) -> dict:
    """Validate the entry line against the gate.

    Rules: non-empty after stripping, already stripped, no newline or tab,
    1-140 characters, ends with a full stop, no double spaces.
    Returns a report dict; raises AssertionError on any failure.
    """
    assert entry, "entry must not be empty"
    assert entry == entry.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"
    assert "\t" not in entry, "entry must not contain tab characters"
    assert 1 <= len(entry) <= MAX_LENGTH, (
        f"entry length {len(entry)} outside 1-{MAX_LENGTH}"
    )
    assert entry.endswith("."), "entry must end with a full stop"
    assert "  " not in entry, "entry must not contain double spaces"
    return {
        "characters": len(entry),
        "words": len(entry.split()),
        "ends_with_period": entry.endswith("."),
        "single_line": True,
        "within_limit": len(entry) <= MAX_LENGTH,
    }


def write_entry(entry: str) -> str:
    """Write the entry to /output/entry.txt (fallback ./output/entry.txt).

    Verifies the round-trip: reads the file back and asserts it matches
    the entry exactly.
    """
    candidates = ["/output/entry.txt", "./output/entry.txt"]
    last_error = None
    for path in candidates:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(entry)
            with open(path, "r", encoding="utf-8") as f:
                back = f.read()
            assert back == entry, f"round-trip mismatch at {path}"
            return os.path.abspath(path)
        except (OSError, AssertionError) as exc:  # pragma: no cover
            last_error = exc
    raise RuntimeError(f"could not write entry to any path: {last_error}")


def main() -> None:
    report = validate_entry(ENTRY)
    path = write_entry(ENTRY)
    print(ENTRY)
    print(f"characters: {report['characters']}")
    print(f"words: {report['words']}")
    print(f"ends with period: {report['ends_with_period']}")
    print(f"single line: {report['single_line']}")
    print(f"within 140-char limit: {report['within_limit']}")
    print(f"written to: {path}")


if __name__ == "__main__":
    main()
