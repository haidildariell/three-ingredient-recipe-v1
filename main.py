"""Three-ingredient home recipe entry."""

ENTRY = "Cremini mushrooms, butter, soy sauce: roast at 450°F for 15 minutes, brush with soy butter, broil 60 seconds—crisp caramel edges, steakhouse umami."

import os

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"
FALLBACK_NAME = "entry.txt"


def entry_text():
    """Return the single-line recipe entry."""
    return ENTRY


def write_entry():
    """Write the entry to /output, falling back to the local folder."""
    text = entry_text()
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    except OSError:
        path = FALLBACK_NAME
        with open(path, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    return path


def main():
    write_entry()
    print(entry_text())


if __name__ == "__main__":
    main()
