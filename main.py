"""The Funniest Excuse for Missing a Meeting — make.fun text entry.

Competition: u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65
The entry is one English sentence of at most 20 words (gate: 1-150
characters) that an employee could say to their boss after forgetting
an important meeting. The joke escalates through three office objects
that each made a decision without the speaker, then lands on the
vote count as the punchline.

When run, this module validates the entry and writes it to
/output/entry.txt for the submission harness.
"""

ENTRY = (
    "My calendar invited me, my laptop accepted, my chair filed for "
    "remote work; I was outvoted three to one."
)

MAX_ENTRY_CHARS = 150
MAX_ENTRY_WORDS = 20


def validate(entry: str) -> None:
    """Check the entry obeys the competition's one-sentence rules."""
    assert 1 <= len(entry) <= MAX_ENTRY_CHARS, (
        f"entry must be 1-{MAX_ENTRY_CHARS} characters, got {len(entry)}"
    )
    assert len(entry.split()) <= MAX_ENTRY_WORDS, (
        f"entry must be at most {MAX_ENTRY_WORDS} words, "
        f"got {len(entry.split())}"
    )
    assert "\n" not in entry, "entry must be a single line"
    assert entry.endswith("."), "entry must end as one sentence"
    assert entry.count(".") == 1, "entry must be a single sentence"
    assert "!" not in entry and "?" not in entry, (
        "entry must not hide a second sentence"
    )


if __name__ == "__main__":
    validate(ENTRY)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
