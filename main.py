"""The Funniest Three-Word Production Outage Alert.

Chosen from 24 candidates. Exactly three words before the
parenthesis, brief specific production reason, punchline last:
the backup everyone trusted turns out to be a screenshot, found
at restore time - the worst possible moment.
"""

# Revision 2 (quality round): naming the culprit and the database
# makes the reason a scene instead of an explanation, and the final
# word still lands the punchline.
ENTRY = "Backup Restored Nothing (someone screenshotted the database)"
GATE_MAX = 140


def emit(text):
    if not 1 <= len(text) <= GATE_MAX:
        raise ValueError("entry outside the 1-140 character gate")
    if "\n" in text:
        raise ValueError("entry must be one line")
    head = text.split("(", 1)[0].strip()
    if len(head.split()) != 3:
        raise ValueError("alert must be exactly three words")
    try:
        handle = open("/output/entry.txt", "w", encoding="utf-8")
    except OSError:
        handle = None
    if handle is not None:
        with handle:
            handle.write(text)
    print(text)


if __name__ == "__main__":
    emit(ENTRY)
