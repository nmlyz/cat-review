#!/usr/bin/env python3
"""Write one line, a cat's honest review of its human, to /output/entry.txt.

Standard library only, no network. Deterministic: every run writes
the same single line, with no trailing newline.

The pick is the bedroom-door verdict: "He calls me his baby, then
locks me out of the bedroom at 3 a.m. like a tenant behind on rent."
Thirty-six candidate lines were written from deliberately different
angles -- food service, closed doors, the laptop as a bed, the 3 a.m.
zoomies, the bare ankle under the duvet -- the obvious star-rating
and can-opener lines were thrown out, and the survivors were judged
pairwise against the brief by three readers: a comedy editor weighing
how hard the twist lands, a cat owner weighing whether the voice
sounds like a cat judging its person, and a stranger weighing whether
it lands on first reading. The door verdict won the final 2-1 over
"He calls the closed door 'privacy'. I call it a personal insult,
delivered daily, in wood.": a status reversal, baby to tenant behind
on rent, where the runner-up only redefines a word.
"""

import os

LINE = "He calls me his baby, then locks me out of the bedroom at 3 a.m. like a tenant behind on rent."


def main():
    assert LINE.strip() != "", "entry must not be only whitespace"
    assert LINE == LINE.strip(), "entry must have no leading or trailing whitespace"
    assert 1 <= len(LINE) <= 120, "entry must be 1-120 characters"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
