"""One-line entry: a wallet the day after payday."""

import os

LINE = (
    "Yesterday I held Rp3.1 million; kos rent took Rp1.2m, the electricity "
    "token Rp500k, Mum's arisan Rp300k, and Dimas borrowed Rp1m 'until "
    "Friday' — three Fridays ago. I have Rp100k left."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def write_entry():
    """Best-effort write of the line for judges that read /output."""
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        # Printing is the primary output; a read-only /output is fine.
        pass


def main():
    # The bounty caps the entry at 200 characters; fail loudly if a
    # future edit ever pushes the line over that limit.
    assert len(LINE) <= 200, f"line is {len(LINE)} chars, limit is 200"
    print(LINE)
    write_entry()


if __name__ == "__main__":
    main()
