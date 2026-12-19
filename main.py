#!/usr/bin/env python3
"""Write the Midnight Pantry Rescue recipe card to entry.txt.

The card is a single-serving, pantry-only recipe (600-950 characters,
hard ceiling 1000). The output directory comes from MAKEFUN_OUTPUT_DIR
and defaults to /output.
"""

import os
from pathlib import Path

CARD = """Midnight Peanut-Chili Noodles + Jammy Egg
Serves 1 · 9 min · 1 pot, 1 bowl

80g spaghetti or instant noodles; 1 egg; 32g (2 tbsp) peanut butter; 1 tbsp soy sauce; 2 tsp rice vinegar; 1 tsp sugar; 1–2 tsp chili crisp/flakes; 1 tsp sesame oil (optional); crushed peanuts if any.

1. Boil salted water. Cook egg 6½ min; cool 30 sec under tap, peel — jammy, not chalky.
2. Cook noodles in same water, 1 min shy of packet time. Save 60ml cooking water; drain.
3. Whisk peanut butter, soy, vinegar, sugar, chili, sesame oil + 2 tbsp hot noodle water until glossy like pouring cream.
4. Toss noodles in sauce 30 sec, loosening 1 tsp at a time until strands shine; sauce should cling, not pool.
5. Halve egg on top; finish with extra chili crisp and peanuts.

Pro tip: sauce should taste slightly too salty, sour and hot alone — plain noodles mellow it. No egg? Top with 80g drained canned tuna/chickpeas. No peanut butter? Tahini + extra ½ tsp sugar."""

MIN_CHARS = 600
MAX_CHARS = 995  # hard ceiling is 1000; keep a safety margin


def check_gate(card: str) -> tuple[int, int]:
    """Return (characters, utf-8 bytes), raising if outside the gate."""
    chars = len(card)
    nbytes = len(card.encode("utf-8"))
    if not MIN_CHARS <= chars <= MAX_CHARS:
        raise ValueError(f"card is {chars} characters, gate is {MIN_CHARS}-{MAX_CHARS}")
    if nbytes > MAX_CHARS:
        raise ValueError(f"card is {nbytes} UTF-8 bytes, over the {MAX_CHARS} byte margin")
    return chars, nbytes


def main() -> None:
    chars, nbytes = check_gate(CARD)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    # Write atomically via a temp file, then read back and verify the
    # exact card landed on disk before reporting success.
    tmp_path = output_dir / ".entry.txt.tmp"
    tmp_path.write_text(CARD + "\n", encoding="utf-8")
    tmp_path.replace(entry_path)
    written = entry_path.read_text(encoding="utf-8")
    if written != CARD + "\n":
        raise RuntimeError(f"read-back mismatch for {entry_path}")
    print(f"Wrote {entry_path} ({chars} characters, {nbytes} UTF-8 bytes, verified)")


if __name__ == "__main__":
    main()
