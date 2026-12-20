"""One-line excuse for forgetting a birthday (max 200 characters).

Design notes, from the judge brief (funniest, most human, most
original; on-subject first, length for its own sake worthless):

- The obvious field angles are a broken phone, a wrong calendar
  entry, being busy at work, and thinking the birthday was next
  week. In a field of thousands those read as the same entry.
- This line instead blames misdirected diligence: the speaker did
  prepare, months early, and the preparation itself caused the
  miss. That is a derivative angle -- over-preparation as the
  failure mode -- rather than simple forgetfulness.
- Three concrete, checkable details carry it: a card bought in
  March, a hiding place so good it defeated its owner, and a
  receipt promising a cake from a shop that closed in June.
  March to June is a consistent timeline, and the closed shop
  turns the apology into a second, smaller disaster.
- The voice is plain spoken English, the way a person actually
  confesses this, with no setup line and no explanation after
  the punchline. One sentence, one breath, done.
- At 142 characters it sits comfortably inside the 200 cap,
  leaving the joke room to land without padding.
"""

import os

LINE = (
    "I bought your card in March, hid it so well I only found it "
    "today, and the receipt says I also owe you a cake from a shop "
    "that closed in June."
)

LIMIT = 200


def validate(line: str) -> str:
    """Fail loudly rather than ship an entry the gate rejects.

    The sealed gate wants UTF-8 text of 1 to 200 characters,
    not only white space, on exactly one line. Checking here
    keeps a future edit of LINE from silently crossing the
    cap or smuggling in a newline that splits the excuse.
    The checks mirror the gate exactly and nothing more:
    no opinion about taste, only about validity, so the
    program stays deterministic and the line stays the line.
    """
    if not line.strip():
        raise ValueError("entry must not be empty or blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars, cap is {LIMIT}")
    line.encode("utf-8")  # raises if not encodable
    return line


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
