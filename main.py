"""Late Again: Funniest One-Line Excuse — make.fun entry.

Writes one line — the funniest excuse for turning up late to work —
to /output/entry.txt (or ./output/entry.txt when run locally without
a sandbox /output directory).

Python 3 standard library only. Fully deterministic: no randomness,
no network, no arguments, no environment reads — so the text the
harness grades is exactly the text rehearsed here.
"""

from __future__ import annotations

import os
import sys

# Candidates drafted for this brief (one line under 160 characters,
# the funniest excuse for being late to work; each candidate on a
# different premise — no alarm, no traffic, no dog — judged against
# the published judge brief, most important criterion first: reads
# as a one-line excuse and is funny on its own; earns its laugh in
# the words themselves; keeps a straight face, like something a
# person would actually say to a boss while stretching the truth;
# finds a premise the rest of the field is unlikely to use; stays
# tight):
# 1. "My phone's Face ID stopped recognizing me this morning, so
#    legally I wasn't even me until 9:40." (95 chars. WINNER — see
#    below.)
# 2. "My robot vacuum trapped me in the bathroom and wouldn't let
#    me out until its battery died." (90 chars. Vivid captor image,
#    but a vacuum trapping someone strains the straight face a boss
#    would believe.)
# 3. "A goose claimed my driveway this morning and I had to
#    negotiate a peace treaty before I could leave." (100 chars.
#    Strong punchline, but animal premises are the field's
#    second-most-likely cluster after alarm/traffic/dog.)
# 4. "My neighbour's parrot learned my alarm sound and now shouts
#    'snooze' at it every morning at six." (96 chars. Original, but
#    the laugh leans on knowing parrots mimic, and it blames a third
#    party the boss cannot verify.)
# 5. "A spider built a web across my front door overnight and
#    honestly I respected the craftsmanship too much to walk through
#    it." (123 chars. Funny deadpan punchline, but a web is trivially
#    walked through, so the excuse collapses; also the longest, with
#    "honestly" as filler.)
# Winner: #1. It is the only candidate with no weak spot against the
# judge's five criteria: plainly an excuse for being late, funny in
# one line; the laugh is a self-contained paradox ("legally I wasn't
# even me until 9:40"); a phone refusing to unlock is a real everyday
# tech failure told with a deadpan legalistic twist, exactly how
# someone stretches the truth to a boss; biometric failure is a
# premise the field is unlikely to use; and at 95 characters every
# word earns its place.
LINE = "My phone's Face ID stopped recognizing me this morning, so legally I wasn't even me until 9:40."

MAX_CHARS = 159

OUTPUT_DIR = "/output"
FALLBACK_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def output_candidates() -> list[str]:
    """Sandbox /output first, ./output as the local fallback."""
    return [
        os.path.join(OUTPUT_DIR, "entry.txt"),
        os.path.join(FALLBACK_DIR, "entry.txt"),
    ]


def main() -> int:
    # Try each candidate in order: the old code only fell back when
    # creating /output failed, but a /output that exists yet is
    # read-only would still crash on the write itself. Now a failed
    # write (not just a failed makedirs) moves on to ./output, and
    # only a failure of every candidate is an error.
    last_error: OSError | None = None
    path = ""
    for candidate in output_candidates():
        try:
            os.makedirs(os.path.dirname(candidate), exist_ok=True)
            with open(candidate, "w", encoding="utf-8", newline="") as handle:
                handle.write(LINE)
            os.chmod(candidate, 0o644)
            path = candidate
            break
        except OSError as exc:
            last_error = exc
            continue
    else:
        print(f"error: could not write entry.txt: {last_error}", file=sys.stderr)
        return 1

    # Read-back verification: the graded file must hold exactly the
    # rehearsed line, 1-159 characters, a single line, and not only
    # whitespace — the same checks the sealed gate applies.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE:
        print(f"error: entry.txt content mismatch: {written!r}", file=sys.stderr)
        return 1
    if not written.strip():
        print("error: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in written or "\r" in written:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= MAX_CHARS:
        print(
            f"error: entry length {len(written)} outside 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {len(written)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
