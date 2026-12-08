"""Write the one-line memecoin pitch to /output/entry.txt."""

import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = (
    "$IAMNOTABUS pays you daily to prove to traffic lights, crosswalks, "
    "and buses that you are not one of them."
)


def validate_entry(entry: str) -> str:
    """Enforce the one-line pitch gate: 1-160 ASCII chars, single line."""
    if not entry.isascii():
        raise ValueError("pitch must be ASCII only")
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"pitch must be 1-160 chars, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("pitch must be a single line")
    if entry != entry.strip():
        raise ValueError("pitch must not have leading/trailing whitespace")
    return entry


def main() -> None:
    entry = validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
