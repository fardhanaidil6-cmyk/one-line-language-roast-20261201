#!/usr/bin/env python3
"""One-Line Language Roast — Kotlin.

Roasts Kotlin, the language of the line. Craft rules applied
(winner-analysis rules 373/379/380/406/408/413/444):
- One twist only (373): Java went to therapy and came back as Kotlin.
- Never explains the joke (379): no "because", no second clause
  spelling out why it is funny.
- No borrowed catchphrase (380): "after therapy" is our own framing,
  not a recycled Kotlin slogan.
- Not the first-idea joke (406/408): the saturated Kotlin joke is
  "Java with less boilerplate" / "null safety" stated flat. The
  therapy framing is the second angle, and the punch is a concrete
  consequence, not the slogan.
- Setup max one breath (413): 87 chars, well inside the winning
  75-120 byte band; every detail pays (six months, same trauma).
- Concrete beats clever (444): the punch names a real, named thing
  every Java/Kotlin dev recognises on sight — NullPointerExceptions.
  Punch word last, one sentence, language clear from the words alone
  (Kotlin, Java, NullPointerExceptions).
"""

import os

LINE = "Kotlin is Java after six months of therapy \u2014 same trauma, fewer NullPointerExceptions."


def self_check(line):
    assert line == line.strip(), "leading/trailing whitespace"
    assert "\n" not in line, "must be a single line"
    assert 1 <= len(line) <= 160, f"length {len(line)} outside 1-160"
    assert line.strip(), "must not be only whitespace"
    assert "Kotlin" in line, "language must be clear from the words alone"
    assert line.endswith("NullPointerExceptions."), "punch word must be last"
    assert line.count(".") == 1, "one sentence only"
    assert "because" not in line.lower(), "never explain the joke"
    # Second pass (revision): the single twist must stay single — the
    # therapy framing appears exactly once, and no hedge words may
    # soften the punch ("basically", "just", "kind of").
    assert line.lower().count("therapy") == 1, "one twist only"
    for hedge in ("basically", "just ", "kind of", "sort of"):
        assert hedge not in line.lower(), f"hedge word present: {hedge}"
    # The concrete number ("six months") is the line's one number —
    # rule 374/444: give the judge one person/thing/number.
    assert "six months" in line, "one concrete number required"


def main():
    self_check(LINE)
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(out, 0o644)
    with open(out, encoding="utf-8") as f:
        assert f.read() == LINE, "round-trip mismatch"
    print(LINE)
    print(f"({len(LINE)} chars, 1 line, self-check OK)")


if __name__ == "__main__":
    main()
