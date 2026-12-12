"""Funniest Loading Screen Tip for Real Life Wins — make.fun entry.

Pure Python standard library. Writes one loading-screen tip (a single
sentence, 21 words) to /output/entry.txt. Fully deterministic: the same
line on every run, no randomness, no network, no input files.

The line was picked from the candidates in DRAFTS.md: a small, familiar
adult chore (trash night) with one clean turn into a vivid, undignified
image (the dawn sprint in slippers and a bathrobe), in second-person,
fake-helpful loading-screen voice.
"""

import os

TIP = (
    "Tip: Take the trash out tonight, unless you enjoy a dawn sprint "
    "in slippers and a bathrobe behind the garbage truck."
)


def check_tip(tip: str) -> None:
    """Guard the brief's hard limits before anything is written.

    One sentence, at most 25 words, and inside the 1-160 byte output
    gate — if a future edit breaks any of these, fail loudly instead
    of silently entering an ineligible line.
    """
    assert tip == tip.strip() and "\n" not in tip, "tip must be one line"
    assert len(tip.split()) <= 25, "tip must be at most 25 words"
    assert tip.endswith(".") and tip.count(".") == 1, "tip must be one sentence"
    assert 1 <= len(tip.encode("utf-8")) <= 160, "tip must fit the byte gate"


def main() -> None:
    check_tip(TIP)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TIP)


if __name__ == "__main__":
    main()
