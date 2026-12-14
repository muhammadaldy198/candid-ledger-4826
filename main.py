"""make.fun entry: The Honest Excuse. Writes one line to /output/entry.txt."""
import os

LINE = ("Boss, I missed the report deadline because I spent three days dreading your notes "
        "on my bad first draft instead of spending one hour writing the bad first draft; "
        "you'll have it, bad, tomorrow at 10am.")


def main() -> None:
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
