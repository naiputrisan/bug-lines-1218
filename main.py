"""Write the self-incriminating bug-report subject line to /output/entry.txt."""

import os

LINE = (
    "BUG: App deleted all 4,000 photos right after I tapped 'Delete all,' "
    "tapped 'Yes, really delete all,' and typed DELETE to confirm it"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
