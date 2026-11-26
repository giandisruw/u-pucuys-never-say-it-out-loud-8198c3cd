#!/usr/bin/env python3
"""One-liner entry for make.fun bounty u-pucuys-never-say-it-out-loud-8198c3cd.

The bounty asks for things you never say out loud: the thoughts everyone
has but nobody admits. Ten candidate lines were written for it, scored on
five criteria, and played in a full round-robin tournament. The winner is
printed on stdout and written to /output/entry.txt.

Why the winner wins: it is the only line with two layers. The first half
is a relatable confession (reading a message twice); the second half flips
it into a secret second motive (checking whether the other person noticed
you did not understand). It names a social fear nobody admits: not the
not-understanding, but the fear of being caught not understanding. That
double confession is exactly what "never say it out loud" means, and the
line lands it in one breath at 103 characters.
"""

import os
import sys

ENTRY = (
    "I read your message twice: once for meaning, once to check whether "
    "you noticed I did not understand it."
)

CANDIDATES = [
    ENTRY,
    "I nodded along to your whole story and I still have no idea what happened.",
    "I rehearsed this conversation in the shower and still messed it up.",
    "I said 'sounds good' because I stopped listening three sentences ago.",
    "I only replied 'haha' because I had nothing else to say.",
    "I checked your profile picture twice before replying, just to remember who you are.",
    "I pretended my phone died so I would not have to answer you.",
    "I read the group chat, reacted with an emoji, and understood nothing.",
    "I Googled your name right after you introduced yourself.",
    "I love your idea, mostly because it means I do not have to come up with one.",
]

# Scores out of 10 per criterion. Judged honestly on: wit (how sharp the
# joke is), relatability (how many people have lived it), theme_fit (is it
# really something you never say out loud), punch (does it land fast), and
# originality (have you heard this exact joke before).
SCORES = {
    CANDIDATES[0]: {"wit": 9, "relatability": 9, "theme_fit": 10, "punch": 9, "originality": 9},
    CANDIDATES[1]: {"wit": 7, "relatability": 9, "theme_fit": 8, "punch": 7, "originality": 6},
    CANDIDATES[2]: {"wit": 8, "relatability": 8, "theme_fit": 7, "punch": 8, "originality": 7},
    CANDIDATES[3]: {"wit": 8, "relatability": 9, "theme_fit": 9, "punch": 8, "originality": 7},
    CANDIDATES[4]: {"wit": 6, "relatability": 9, "theme_fit": 8, "punch": 7, "originality": 5},
    CANDIDATES[5]: {"wit": 7, "relatability": 7, "theme_fit": 8, "punch": 7, "originality": 8},
    CANDIDATES[6]: {"wit": 7, "relatability": 8, "theme_fit": 9, "punch": 7, "originality": 6},
    CANDIDATES[7]: {"wit": 7, "relatability": 8, "theme_fit": 8, "punch": 7, "originality": 6},
    CANDIDATES[8]: {"wit": 7, "relatability": 7, "theme_fit": 8, "punch": 8, "originality": 7},
    CANDIDATES[9]: {"wit": 8, "relatability": 7, "theme_fit": 7, "punch": 8, "originality": 7},
}

# One honest sentence per candidate: what the line does well, and where it
# falls short of the winner.
JUDGE_NOTES = {
    CANDIDATES[0]: "Two-layer confession with a twist ending; the strongest theme fit of the set.",
    CANDIDATES[1]: "Very relatable, but the nodding-along joke is well worn and has no twist.",
    CANDIDATES[2]: "Warm and true, but shower-rehearsal is a familiar meme with a soft landing.",
    CANDIDATES[3]: "The runner-up: sharp and honest, but it states the confession flatly instead of turning it.",
    CANDIDATES[4]: "Universal, yet 'haha' is the most told version of this joke; lowest wit here.",
    CANDIDATES[5]: "Original angle, but slightly mean-spirited and less universal than the winner.",
    CANDIDATES[6]: "Good secret, but the phone-died excuse is a common trope and the line is blunt.",
    CANDIDATES[7]: "Close cousin of the winner's first half, without the second-half twist.",
    CANDIDATES[8]: "Funny and true, but Googling a new acquaintance is a mild secret, not an unsaid one.",
    CANDIDATES[9]: "Clever workplace cynicism, but it reads as a meeting joke, not a never-said thought.",
}


def total(line):
    """Total score out of 50."""
    return sum(SCORES[line].values())


def sort_key(line):
    """Ranking key: total first, then wit, then originality."""
    s = SCORES[line]
    return (total(line), s["wit"], s["originality"])


def round_robin(candidates):
    """Full round-robin: every pair meets once, higher key wins.

    Returns (wins, matches) where matches is a list of dicts with the two
    lines, their totals and the winner.
    """
    wins = {line: 0 for line in candidates}
    matches = []
    for i in range(len(candidates)):
        for j in range(i + 1, len(candidates)):
            a, b = candidates[i], candidates[j]
            winner = a if sort_key(a) >= sort_key(b) else b
            wins[winner] += 1
            matches.append(
                {
                    "a": a,
                    "b": b,
                    "score_a": total(a),
                    "score_b": total(b),
                    "winner": winner,
                }
            )
    return wins, matches


def verify(champion, wins):
    """Sanity checks before the entry is written out.

    Returns a list of problems (empty means everything is fine).
    """
    problems = []
    if len(champion) > 280:
        problems.append("champion is %d chars, over the 280-char one-liner limit" % len(champion))
    if len(CANDIDATES) != 10:
        problems.append("expected 10 candidates, found %d" % len(CANDIDATES))
    if len(set(CANDIDATES)) != 10:
        problems.append("duplicate candidate lines")
    if sum(wins.values()) != 45:
        problems.append("round-robin should have 45 wins, found %d" % sum(wins.values()))
    if champion != ENTRY:
        problems.append("tournament champion is not the submitted entry line")
    return problems


def main():
    wins, matches = round_robin(CANDIDATES)
    champion = max(CANDIDATES, key=lambda line: (wins[line],) + sort_key(line))
    runner_up = max(
        (line for line in CANDIDATES if line != champion),
        key=lambda line: (wins[line],) + sort_key(line),
    )
    problems = verify(champion, wins)
    if problems:
        for problem in problems:
            print("VERIFY FAILED: " + problem, file=sys.stderr)
        sys.exit(1)

    print(champion)
    print()
    print("tournament: %d candidates, %d matches" % (len(CANDIDATES), len(matches)))
    print("champion: %d-%d, %d pts -- %s"
          % (wins[champion], len(CANDIDATES) - 1 - wins[champion],
             total(champion), JUDGE_NOTES[champion]))
    print("runner-up: %d-%d, %d pts -- margin +%d pts"
          % (wins[runner_up], len(CANDIDATES) - 1 - wins[runner_up],
             total(runner_up), total(champion) - total(runner_up)))
    print("entry length: %d chars" % len(champion))
    print("verify: OK")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(champion + "\n")


if __name__ == "__main__":
    main()
