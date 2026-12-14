import os

# The fridge light keeps the 3 a.m. evidence; the cat is innocent.
LINE = (
    "I watched you eat your roommate's last dumpling 'to save it "
    "from expiring'; at breakfast I'll blame the cat, but we both "
    "know who purred."
)


GATE = 160  # competition character limit; the dumpling line must fit


def entry_line():
    """Return the one line, exactly as it goes to the judge."""
    assert len(LINE) <= GATE, f"line is {len(LINE)} chars, gate is {GATE}"
    return LINE


def main():
    """Write the line where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(entry_line())
    print(entry_line())


if __name__ == "__main__":
    main()
