"""Empty mug 3 PM text — one-line entry."""

# A coaster is apparently too much to ask at 3 PM.
ENTRY = "coworker’s mug has a coaster and respect while mine has a kiss mark since nine."


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert len(ENTRY) <= 160, "entry must stay within 160 characters"
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
