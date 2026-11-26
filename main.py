"""Entry for make.fun bounty "The Funniest Sick-Day Excuse".

One line, 140 characters: a houseplant files an HR complaint and the
worker must attend mediation — with the plant. The joke is built on
the laugh recipe the judge brief weighs — half believable, fresh idea,
twist near the end, real-person message, no wasted words:

  1. Half believable: "Can't come in —" opens like a real message to
     the boss, and a houseplant complaint is absurd yet just plausible
     enough as office-bureaucracy satire to half-believe for a beat.
  2. Fresh idea: not a fever, a dog, a dead grandmother, a sneeze, a
     bad back, a cat, a car, or a printer — a houseplant that files a
     formal complaint about its watering schedule. Three layers of
     absurdity (plant, HR, mediation) nobody else in the field used.
  3. Twist near the end: "HR says I have to attend mediation" is the
     setup's payoff, and the final three words — "With the plant." —
     land the laugh on the very last beat, a separate sentence so the
     punchline arrives after the reader thinks the line is done.
  4. Real-person message: reads exactly like someone typing a
     sick-day text to their boss, not a joke built for a contest.
  5. No wasted words: every clause works — the plant, the complaint,
     the watering schedule, HR, the mediation, the plant again.

Delete the last sentence and the joke loses its punchline: attending
mediation *with the plant* is the laugh, not decoration.
140 characters, under the 200 cap.
"""

# Premis: tanaman mengadu ke HR soal jadwal penyiraman — birokrasi kantor yang absurd tapi setengah bisa dipercaya.
# Batas: entri 140 karakter, di bawah cap 200 karakter bounty — jangan tambah kata lagi.
from pathlib import Path

TEXT = "Can't come in \u2014 my houseplant finally filed a complaint about the watering schedule, and HR says I have to attend mediation. With the plant."

OUT = Path("/output/entry.txt")


def check_len(text, lo=1, hi=200):
    size = len(text)
    assert lo <= size < hi, f"entry must be {lo}-{hi - 1} chars, got {size}"
    assert text.strip(), "entry must not be whitespace only"
    return size


def check_gate(text):
    """Mirror the bounty gate, plus the judge's clean-read bar.

    UTF-8, 1-200 chars, not whitespace only — and no control characters:
    the judge reads the line out loud, so anything that cannot be read
    cleanly (tab, NUL, escape sequences) fails here, not on stage.
    """
    text.encode("utf-8")
    bad = [ch for ch in text if ord(ch) < 0x20 and ch not in "\n"]
    assert not bad, f"entry has control characters: {[hex(ord(c)) for c in bad]}"
    assert text == text.strip(), "entry must not start/end with whitespace"
    return check_len(text)


def save_line(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        fh.write(text)


def main():
    check_gate(TEXT)
    save_line(OUT, TEXT)
    saved = OUT.read_text(encoding="utf-8")
    assert saved == TEXT, "round-trip mismatch"
    print(f"wrote {len(TEXT)} chars to {OUT}")


if __name__ == "__main__":
    main()
