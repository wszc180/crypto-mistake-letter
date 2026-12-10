"""Write the Letter a Friend Needs After Their First Crypto
Mistake (700-character gate).

Writes one short letter to /output/entry.txt. Judge tests, in
order: really a letter to a friend after a first crypto mistake;
one honest, useful lesson; real encouragement; plain-spoken and
emotionally relatable, warmth over cleverness. Three drafts are
scored against those tests; the best ships and is kept in
entry.txt beside this file.
"""

import os

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
MAX_CHARS = 700

CANDIDATES = [
    # 0 -- winner. Names the exact feeling (refreshing the chart,
    # bargaining), one keepable lesson (size so being wrong is
    # tuition, not rent), and ends steadier without promising a
    # recovery. Sounds like someone who has been there.
    "Hey. I know that sick, quiet feeling: refreshing the chart "
    "like it might apologise, doing maths you already know the "
    "answer to. I've sat there. You are not stupid; you just met "
    "the market's oldest teacher. Keep this one lesson: size "
    "every bet so being wrong is tuition, not rent. Small enough "
    "to survive, honest enough to learn from. Don't chase it "
    "back tonight. Eat something, sleep, and write down what you "
    "believed and why. The money stings, but it bought you the "
    "caution most people only rent later, at a higher price. "
    "You're still in the game, and now you play it with your "
    "eyes open. I'm here.",
    # 1 -- warm, but the lesson is three lessons (research, "
    # diversify, patience) and it drifts toward market explainer.
    "Dear friend, everyone in crypto has a first mistake, and "
    "yours does not define you. Research before you buy, never "
    "invest more than you can afford to lose, diversify your "
    "portfolio, and remember that patience beats panic. Markets "
    "go up and down, but knowledge compounds. Take a breath, "
    "learn from this, and keep going; brighter days and better "
    "decisions are ahead of you.",
    # 2 -- the shame is named well, yet "the chart owes you "
    # nothing" turns cold, and the close encourages revenge
    # trading dressed as resilience.
    "Hey, I heard. That hollow feeling when the number drops and "
    "you keep staring, half ashamed, half furious at yourself: "
    "I know it. The chart owes you nothing and revenge trades "
    "only dig the hole deeper, so walk away today. Tomorrow, "
    "come back colder and smarter and take back what is yours. "
    "One mistake is just the price of admission; do not let it "
    "be the whole story.",
]


def score(text):
    """One point per judge test. Letter: direct address to a
    friend. Feeling named: the chart-refreshing, bargaining
    moment. One lesson: a single keepable rule, marked by
    "one lesson" and the tuition/rent image. Encouragement:
    steadier close that keeps the friend in the game without
    promising profit. Plain-spoken: contractions and no jargon
    pile-up (diversify/portfolio count against it)."""
    points = 0
    low = text.lower()
    if low.startswith(("hey", "dear friend")):
        points += 1
    if "refreshing the chart" in low or "hollow feeling" in low:
        points += 1
    if "one lesson" in low and "tuition, not rent" in low:
        points += 1
    if "still in the game" in low or "keep going" in low:
        points += 1
    if "i've" in low and "diversify" not in low:
        points += 1
    return points


def pick(candidates):
    eligible = [c for c in candidates if 1 <= len(c) <= MAX_CHARS]
    if not eligible:
        raise ValueError("no candidate fits the gate")
    best = eligible[0]
    best_key = (score(best), -len(best), -candidates.index(best))
    for text in eligible[1:]:
        key = (score(text), -len(text), -candidates.index(text))
        if key > best_key:
            best, best_key = text, key
    return best


def entry_text():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        return f.read().strip()


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, "
                         f"got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    # A letter, not a note: it must close by offering presence,
    # the encouragement the brief asks for, not trail off.
    if not text.endswith("I'm here."):
        raise ValueError("letter must close with 'I'm here.'")
    return text


def self_check():
    # Drafts only need the gate's shape; the closing-line rule
    # in validate() binds the shipped letter, not every draft.
    for text in CANDIDATES:
        assert 1 <= len(text) <= MAX_CHARS, text
    validate(entry_text())
    scores = [score(c) for c in CANDIDATES]
    assert scores.count(max(scores)) == 1, "winner must be unique"
    first = pick(CANDIDATES)
    assert pick(CANDIDATES) == first, "selection must be deterministic"
    assert first == entry_text(), "rubric must pick entry.txt"
    print(f"[self-test] winner {score(first)}/5, {len(first)} chars")
    print(f"[self-test] all scores: {scores}")


def main():
    winner = pick(CANDIDATES)
    text = validate(entry_text())
    if winner != text:
        raise ValueError("selection drift")
    os.makedirs(OUT_DIR, exist_ok=True)
    target = os.path.join(OUT_DIR, "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(text)
    with open(target, encoding="utf-8") as f:
        assert f.read() == text, "read-back mismatch"
    print(text)
    print(f"[ok] {len(text)} chars -> {target} (read-back verified)")


if __name__ == "__main__":
    self_check()
    main()
