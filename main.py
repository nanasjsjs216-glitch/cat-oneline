#!/usr/bin/env python3
"""Describe Your Cat in One Line — deterministic one-line entry writer.

Writes the exact bounty entry (141 characters) to an output file, with no
trailing newline. Stdlib only, no network, no clock, no randomness.

The entry:
    Mochi, my grey tabby, collects rent in kibble, inspects me at 4 a.m.
    by sitting on my face, and evicted me from my own chair — I pay on time.
"""

import argparse
import os
import sys

ENTRY = (
    "Mochi, my grey tabby, collects rent in kibble, "
    "inspects me at 4 a.m. by sitting on my face, "
    "and evicted me from my own chair \u2014 I pay on time."
)

MAX_LENGTH = 200
DEFAULT_OUTPUT = "/output/entry.txt"


def validate_entry(entry: str) -> bytes:
    """Validate the entry and return its exact UTF-8 bytes.

    Rules: non-empty, a single line (no CR/LF), no control characters,
    at most MAX_LENGTH characters, valid UTF-8. Any failure raises
    ValueError before any file is written, so no partial output exists.
    """
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in entry):
        raise ValueError("entry must not contain control characters")
    if len(entry) > MAX_LENGTH:
        raise ValueError(
            "entry is %d characters, longer than the %d limit"
            % (len(entry), MAX_LENGTH)
        )
    try:
        return entry.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry is not valid UTF-8: %s" % exc) from exc


def write_entry(entry: str, output_path: str) -> None:
    """Write the entry bytes atomically, without a trailing newline."""
    data = validate_entry(entry)
    directory = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(directory, exist_ok=True)
    tmp_path = output_path + ".tmp"
    with open(tmp_path, "wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, output_path)
    os.chmod(output_path, 0o644)


def main(argv=None) -> int:
    """Run the writer. Returns 0 on success, 1 on any failure.

    Validation failures and I/O errors are reported on stderr and return
    1; nothing is written when validation fails.
    """
    parser = argparse.ArgumentParser(
        description="Write the one-line cat description entry to a file."
    )
    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT,
        help="output file path (default: %(default)s)",
    )
    args = parser.parse_args(argv)
    try:
        write_entry(ENTRY, args.output)
    except (ValueError, OSError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
