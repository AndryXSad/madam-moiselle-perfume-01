# Madam Moiselle perfume recipe entry (Python 3.13, standard library only).
#
# Writes one fixed DIY recipe to /output/entry.txt: an original
# "inspired by" recreation of Madam Moiselle from its public notes
# (the commercial formula is proprietary). The recipe is deterministic:
# the same bytes on every run, no network, no randomness, no input read.
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for
# /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
#
# Design of the recipe (kept under the 280-character gate):
# - All 14 public notes appear, grouped top / heart / base, each with
#   a drop count, so the scent profile is faithful and followable.
# - 30 ml perfumer's alcohol carries 34 drops of oil in total
#   (top 15, heart 9, base 10), about a 5% dilution: strong enough to
#   smell like the original's bright citrus opening, floral heart and
#   warm musky drydown, weak enough to wear safely.
# - Maceration: rest 4 weeks in the dark, then filter, so the notes
#   blend instead of smelling raw.
# - Safety closes the recipe: patch-test the skin, never ingest, keep
#   away from flame (alcohol base).

import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

RECIPE = (
    "Madam Moiselle: 30ml alcohol. "
    "Top: bergamot 6, orange 4, mandarin 3, orange blossom 2. "
    "Heart: Turkish rose 3, jasmine 3, ylang ylang 2, mimosa 1. "
    "Base: patchouli 2, vetiver 2, vanilla 2, tonka 1, opoponax 1, "
    "white musk 2. "
    "Rest 4wk dark; filter. Patch-test; no ingest; no flame"
)


def main() -> None:
    out_dir = Path(OUTPUT_DIR)
    out_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts characters, so the file
    # holds exactly the recipe text and nothing else.
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
