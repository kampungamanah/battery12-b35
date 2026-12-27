#!/usr/bin/env python3
"""Battery at 12 Percent: the funniest one-line excuse.

The judge weighs, in order: on-subject excuse, wit (unexpected angle),
punchiness (last word does the work), battery voice (smug/sly first
person), freshness. Gate: 1-140 chars. Target here: <=75 chars, at
least 3 concrete specifics (12%, times, apps, objects), punchline in
the final clause.

Each candidate carries hand ratings for wit/voice/freshness (0-10);
specifics, length and punch placement are computed from the text so
the ranking is auditable.
"""
import os
import re

# (line, wit, voice, freshness)
CANDIDATES = [
    ("I'm at 12%: Maps home, your 7am alarm, or your ex's 3am 'u up?' Choose.", 10, 9, 9),
    ("12%, and you open Camera, Maps, her story: I'm not dying, I'm leaving.", 9, 10, 8),
    ("I'm 12%: I can save your 7am alarm or your ex's 3am text. Choose.", 8, 9, 8),
    ("At 12% you chose flashlight, Maps, her story. I'm not dead; I resigned.", 9, 9, 7),
    ("12% left: 9 minutes of Maps, 40 alarms, or one honest 'I'm outside' lie.", 8, 7, 8),
    ("I'm at 12%: enough for 47 alarms, one Maps detour, zero of her texts.", 8, 8, 7),
    ("40 tabs, max brightness, 12%: you didn't drain me, you evicted me.", 8, 9, 7),
    ("I'm 12%, not 0: the other 12 is a tip for surviving your group chat.", 7, 8, 8),
    ("12% is plenty; it's your 6am gym alarm I'm refusing to witness.", 7, 9, 7),
    ("Dying at 12%? I carried TikTok, Maps and your torch. Call it retirement.", 7, 8, 6),
    ("I'm at 12%: text her back yourself, I only fund emergencies and alarms.", 7, 9, 6),
    ("12% left and you film in 4K: I'm not a battery, I'm a hostage.", 7, 8, 6),
    ("Sorry, 12%: I spent the rest watching you refresh her profile 30 times.", 8, 8, 6),
]

SPECIFIC_RE = re.compile(
    r"12%|\d+\s?(?:am|tabs|alarms|minutes|times|K)|Maps|Camera|TikTok|"
    r"flashlight|torch|alarm|story|group chat|profile|brightness|u up|outside|texts?|home"
)
PUNCH_ENDINGS = ("one.", "leaving.", "Choose.", "resigned.", "lie.", "texts.",
                 "me.", "chat.", "witness.", "retirement.", "alarms.", "hostage.")


def score(line, wit, voice, freshness):
    specifics = len(SPECIFIC_RE.findall(line))
    length = len(line)
    # Punchiness: short line, punch word last, contrast marker present.
    punch = 0
    if length <= 75:
        punch += 4
    elif length <= 90:
        punch += 2
    if line.endswith(PUNCH_ENDINGS):
        punch += 3
    if any(m in line for m in (" or ", "Pick", "Choose", "not dying", "not dead")):
        punch += 3
    total = wit * 3 + punch * 2 + voice * 2 + freshness + min(specifics, 6)
    return total, specifics, punch


def main():
    ranked = []
    for line, wit, voice, freshness in CANDIDATES:
        total, specifics, punch = score(line, wit, voice, freshness)
        ranked.append((total, line, wit, punch, voice, freshness, specifics))
    ranked.sort(key=lambda r: -r[0])

    print(f"{'score':>5} {'len':>3} {'spec':>4} wit punch voice fresh  line")
    for total, line, wit, punch, voice, freshness, specifics in ranked:
        print(f"{total:>5} {len(line):>3} {specifics:>4}  {wit}   {punch}     {voice}     {freshness}   {line}")

    assert len(CANDIDATES) >= 12, "need at least 12 candidates"
    assert ranked[0][0] > ranked[1][0], "winner must be strictly untied"
    winner = ranked[0][1]
    assert "\n" not in winner, "one line only"
    assert 1 <= len(winner) <= 140, "kit gate: 1-140 chars"
    assert len(winner) <= 75, "target: <=75 chars"
    assert "12%" in winner, "on subject: dying at 12 percent"
    assert ranked[0][6] >= 3, "at least 3 concrete specifics"
    assert winner.endswith(PUNCH_ENDINGS), "punchline must land on the final word"
    print(f"\nWinner ({len(winner)} chars, {ranked[0][6]} specifics): {winner}")

    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(winner + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(winner + "\n")


if __name__ == "__main__":
    main()
