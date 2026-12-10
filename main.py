#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe — make.fun entry.

Writes one short DIY recipe that rebuilds the Dior Sauvage scent at home
from its public notes (inspired-by, not the commercial formula) to
/output/entry.txt. Pure Python standard library only; deterministic.
"""

import os
import sys

RECIPE = (
    "Inspired-by Dior Sauvage EDT, 50 ml at 20%. Concentrate (10 ml), "
    "built base-first: stir 3.0 ml ambroxan 10% with 1.0 ml vanilla "
    "absolute; macerate 7 days, shaking daily. Add 2.0 ml lavender, "
    "0.5 ml Sichuan pepper CO2 and 0.5 ml star anise; rest 7 days "
    "\u2014 the peppered heart. Add 3.0 ml Calabrian bergamot (FCF) "
    "last; rest 7 days \u2014 the bright top. Dilute: pour the "
    "concentrate into 40 ml perfumer's alcohol (95%), shake, chill 48 "
    "hours, filter through paper, then rest 7 days before wearing. "
    "Safety: patch-test one drop on the inner forearm, wait 24 hours; "
    "alcohol is flammable \u2014 no flame or heat while mixing; mix "
    "with ventilation; store in dark glass, cool and out of sunlight; "
    "keep away from children; stop use if skin reddens."
)

OUTPUT_PATH = "/output/entry.txt"


def selftest() -> int:
    """Prove the entry is deterministic: write it twice to temp files
    and compare the bytes. Returns 0 on success, 1 on any mismatch."""
    import tempfile

    first = second = None
    with tempfile.TemporaryDirectory() as tmp:
        p1 = os.path.join(tmp, "a.txt")
        p2 = os.path.join(tmp, "b.txt")
        for path in (p1, p2):
            with open(path, "w", encoding="utf-8") as f:
                f.write(RECIPE)
        with open(p1, "rb") as f:
            first = f.read()
        with open(p2, "rb") as f:
            second = f.read()
    ok = (
        first == second
        and first == RECIPE.encode("utf-8")
        and 1 <= len(RECIPE) <= 1000
        and bool(RECIPE.strip())
    )
    print(f"selftest: {'PASS' if ok else 'FAIL'} "
          f"({len(RECIPE)} chars, two writes byte-identical)")
    return 0 if ok else 1


def main() -> int:
    if len(sys.argv) > 1 and sys.argv[1] == "--selftest":
        return selftest()
    text = RECIPE
    if not (1 <= len(text) <= 1000):
        print(f"entry length {len(text)} outside 1-1000", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is whitespace only", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {OUTPUT_PATH}: {len(text)} chars, "
          f"{len(text.encode('utf-8'))} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
