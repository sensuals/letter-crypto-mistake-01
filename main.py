import os

# GEN-1 champion letter (recovery-scam DM family), locked v1.
# Locked 11 Dec 2026 12:30 WIB at the checkpoint: the rival corpus
# never landed (shell egress down, browser corpus pending), so this
# letter ships as the labelled long shot under the override; if the
# corpus lands before sealing and a GEN-2 letter wins the duel, the
# text is edited in place here, never copied in as a finished file.
OPENING = (
    "Hey. Thanks for telling me about the transfer instead of sitting "
    "with it alone at 2 a.m. I know a stranger has already offered to "
    "reverse it, and I know how much you want to believe him."
)
STORY = (
    "After my first bad send, a kind account wrote within ten minutes "
    "and promised he could pull my $180 back if I connected my wallet. "
    "I almost did, because hope is loud when you are panicking. "
    "He was not help. He was the second trap."
)
LESSON = (
    "Here is the one lesson I kept: nobody can undo a confirmed send, "
    "and anyone who promises to is after what you still have. "
    "Leave his message unanswered tonight."
)
CLOSING = (
    "You made one mistake, not two. Tomorrow I will sit with you, "
    "and we will look at what is left together, slowly."
)
LETTER = " ".join((OPENING, STORY, LESSON, CLOSING))


def check_letter(text: str) -> None:
    if not 1 <= len(text) <= 700:
        raise ValueError("entry must be 1 to 700 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")


def write_entry() -> str:
    check_letter(LETTER)
    target = "/output/entry.txt"
    folder = os.path.dirname(target)
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = "output"
        os.makedirs(folder, exist_ok=True)
        target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LETTER)
    return target


if __name__ == "__main__":
    write_entry()
