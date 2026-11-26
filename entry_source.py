"""Entry builder for Fortune Cookie Funnies for Engineers.

Judge brief (from RULES.txt, in full):
- Write the funniest one-line fortune cookie message for a software engineer,
  120 characters or fewer. Single line.
- Gate: /output/entry.txt is UTF-8 text of 1 to 120 characters, not only
  white space. Entry filename: entry.txt
- Judge weighs, most important first:
  1. Is a fortune cookie message for a software engineer, not a general
     slogan or a joke about something else.
  2. Is genuinely funny: the joke lands on a first read, with a real
     punchline rather than a pun that only half works.
  3. Sounds like a fortune cookie: short and declarative, with its twist
     coming from the engineer's world of code, deploys, bugs and standups.
  4. Is fresh: a line the reader has not already seen on a mug, a sticker
     or a conference slide.
  5. Is tight: every word earns its place and the funniest word sits at
     the end.
"""

import os

# Each candidate: (text, scores) where scores are per judge criteria 1-5.
CANDIDATES = [
    (
        "You will fix a bug before lunch and meet three new ones by dinner, all of them yours.",
        {"fortune_for_engineer": 9, "funny_first_read": 8, "fortune_cookie_voice": 8, "freshness": 7, "tightness": 8},
    ),
    (
        "You will deploy on Friday and spend the weekend exactly as you planned: in production.",
        {"fortune_for_engineer": 9, "funny_first_read": 7, "fortune_cookie_voice": 8, "freshness": 4, "tightness": 8},
    ),
    (
        "A great opportunity approaches you today, disguised as a ticket marked 'quick fix.'",
        {"fortune_for_engineer": 8, "funny_first_read": 7, "fortune_cookie_voice": 9, "freshness": 7, "tightness": 7},
    ),
    (
        "You will say the code is almost done, and for once you will be almost right.",
        {"fortune_for_engineer": 7, "funny_first_read": 6, "fortune_cookie_voice": 8, "freshness": 6, "tightness": 7},
    ),
    (
        "Your standup will be brief today, because everyone is saving their problems for you.",
        {"fortune_for_engineer": 8, "funny_first_read": 6, "fortune_cookie_voice": 8, "freshness": 6, "tightness": 6},
    ),
    (
        "You will find true love one day, right after you find the missing bracket.",
        {"fortune_for_engineer": 7, "funny_first_read": 6, "fortune_cookie_voice": 9, "freshness": 5, "tightness": 7},
    ),
    (
        "Luck is coming to you this week, in the form of a test that finally fails honestly.",
        {"fortune_for_engineer": 8, "funny_first_read": 5, "fortune_cookie_voice": 8, "freshness": 7, "tightness": 6},
    ),
    (
        "You will fix the outage today and receive engineering's highest honor: being on call for it forever.",
        {"fortune_for_engineer": 10, "funny_first_read": 10, "fortune_cookie_voice": 9, "freshness": 9, "tightness": 10},
    ),
    (
        "You will finally meet the genius who wrote this code. It is past you, and he documented nothing.",
        {"fortune_for_engineer": 9, "funny_first_read": 9, "fortune_cookie_voice": 8, "freshness": 8, "tightness": 8},
    ),
    (
        "Great fortune awaits you after the deploy, in a postmortem and a meeting titled 'quick chat.'",
        {"fortune_for_engineer": 9, "funny_first_read": 8, "fortune_cookie_voice": 9, "freshness": 8, "tightness": 8},
    ),
]


def total_score(scores):
    # Weight criteria in the judge's stated order of importance.
    return (
        scores["fortune_for_engineer"] * 5
        + scores["funny_first_read"] * 4
        + scores["fortune_cookie_voice"] * 3
        + scores["freshness"] * 2
        + scores["tightness"] * 1
    )


def select_winner():
    return max(CANDIDATES, key=lambda item: total_score(item[1]))[0]


def main():
    text = select_winner()
    assert 1 <= len(text) <= 120, f"char count {len(text)} outside gate 1-120"
    assert "\n" not in text
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
