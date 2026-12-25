from pathlib import Path

TEXT = "In 2030, your calendar AI will cancel your boring meeting and book you a short walk without asking first."


def main():
    errors = []
    written = 0
    for path in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(TEXT, encoding="utf-8")
            written += 1
        except OSError as exc:
            errors.append(exc)
    if written == 0 and errors:
        raise errors[0]


if __name__ == "__main__":
    main()
