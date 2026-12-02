"""One-Star Reviews of Planet Earth — entry writer.

Writes the one-line 1-star review of Planet Earth to
$MAKEFUN_OUTPUT_DIR/entry.txt, then reads it back and verifies it
against the competition gate (UTF-8 text, 1-159 characters, not
whitespace-only, a single line, no trailing newline).

The entry:

    One star. Beautiful views, but the landlord charges rent every
    month, never fixes the heating, and evicts you for dying.

Why it targets the judge's criteria, most important first:
1. Review, not a stray joke: it opens "One star." and reads as a
   tenant's complaint about the planet itself.
2. First-read laugh from the observation itself: the planet is
   framed as a rented flat with a bad landlord — absurd, but the
   logic holds all the way through.
3. Specific, recognisable complaint: monthly rent, heating never
   fixed, eviction — concrete flaws every reader has met, not a
   vague grumble about weather or Mondays.
4. One tight line: a clear turn at "but", nothing wasted, and the
   twist lands in the final clause, "evicts you for dying".
5. Fresh angle: a landlord review of Earth still amuses on a
   second read, because the eviction-for-dying punchline reframes
   the whole complaint.

Standard library only. No network, no secrets, no third-party code.
"""

import os
import sys

ENTRY = (
    "One star. Beautiful views, but the landlord charges rent every "
    "month, never fixes the heating, and evicts you for dying."
)

MIN_LENGTH = 1
MAX_LENGTH = 159


def fail(message):
    """Print an error to stderr and exit non-zero."""
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        fail("MAKEFUN_OUTPUT_DIR is not set")

    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError as exc:
        fail("cannot create output directory %r: %s" % (output_dir, exc))

    path = os.path.join(output_dir, "entry.txt")

    # Write to a temporary file in the same directory and rename it into
    # place, so a crash mid-write can never leave a half-written entry.
    tmp_path = path + ".tmp"
    try:
        with open(tmp_path, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
        os.replace(tmp_path, path)
    except OSError as exc:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        fail("cannot write %r: %s" % (path, exc))

    # Read back and verify against the gate, exactly as scored.
    try:
        with open(path, "r", encoding="utf-8", newline="") as handle:
            written = handle.read()
    except OSError as exc:
        fail("cannot read back %r: %s" % (path, exc))

    if written != ENTRY:
        fail("read-back mismatch: entry.txt does not match ENTRY")
    if not (MIN_LENGTH <= len(written) <= MAX_LENGTH):
        fail(
            "entry length %d is outside the gate range %d-%d"
            % (len(written), MIN_LENGTH, MAX_LENGTH)
        )
    if not written.strip():
        fail("entry is whitespace-only")
    if "\n" in written or "\r" in written:
        fail("entry must be a single line")
    if written != written.rstrip("\n"):
        fail("entry must not end with a trailing newline")

    print("wrote %s (%d characters)" % (path, len(written)))


if __name__ == "__main__":
    main()
