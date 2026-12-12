import os

LINE = (
    "Yesterday I held Rp3.1 million; kos rent took Rp1.2m, the electricity "
    "token Rp500k, Mum's arisan Rp300k, and Dimas borrowed Rp1m 'until "
    "Friday' — three Fridays ago. I have Rp100k left."
)


def main():
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
