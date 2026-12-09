"""Funniest "I'm Not a Robot" Proof Wins — one-sentence proof writer.

Judge brief, in order: a single sentence that works as proof its writer
is human, not an AI passing a test; laugh on first read through surprise,
specificity or a turn of phrase; a concrete human detail, habit or memory
an AI would struggle to claim as its own; inside 25 words, lands in one
breath; confident and controlled, not a pile of jokes. A bare assertion
("I am human") fails criterion 3, so the proof is one small, specific,
pointlessly human habit: reheating the same coffee three times and still
forgetting to drink it. No AI would claim that, and no human doubts it.
"""

import os

ENTRY = "I reheated the same coffee three times this morning and still forgot to drink it."

# Gate (competition.yaml): /output/entry.txt is UTF-8 text of 1 to 250
# characters, not only white space. Brief: a single sentence, at most 25 words.
MAX_CHARS = 250
MAX_WORDS = 25


def self_check(line: str) -> None:
    text = line.strip()
    assert text, "entry must not be blank"
    assert "\n" not in text, "entry must be a single line"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, gate is {MAX_CHARS}"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    words = text.split()
    assert len(words) <= MAX_WORDS, f"entry is {len(words)} words, brief cap is {MAX_WORDS}"
    assert len(words) >= 10, "too short to carry a concrete human detail"
    # The proof needs a concrete human habit, not a bare assertion.
    assert "I " in text and any(w in text.lower() for w in ("coffee", "morning")), \
        "entry must carry a concrete human detail"


def main() -> None:
    self_check(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars, {len(ENTRY.split())} words to {path}")


if __name__ == "__main__":
    main()
