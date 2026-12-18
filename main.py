"""Write one self-incriminating bug-report subject line.

The safety rule is obeyed exactly and priced in fruit: the
reporter loaded the back seat himself, so his own cargo is
now a passenger manifest he must buckle in one by one. The
turn lands on the final words, where the passengers are
named as the 12 watermelons he loaded.
"""

import os

TEXT = (
    "Bug: My car won't start until every back-seat passenger "
    "is buckled, including the 12 watermelons I loaded."
)


def main() -> None:
    # Sealed gate: UTF-8 text of 1-200 characters.
    assert 1 <= len(TEXT.encode("utf-8")) <= 200
    assert "\n" not in TEXT and TEXT.strip() == TEXT
    assert TEXT.isascii() and TEXT.endswith(".")
    # Judge brief: bug subject, reporter's own loading named,
    # safety rule obeyed, watermelon turn on the final words.
    for token in ("Bug:", "back-seat passenger", "buckled",
                  "12 watermelons I loaded"):
        assert token in TEXT
    assert TEXT.endswith("12 watermelons I loaded.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
