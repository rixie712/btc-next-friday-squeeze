import os

# Short Squeeze Friday, first draft after team review.
ENTRY = '$97,420 next Friday: steady ETF inflows meet a crowded short book above $95k, and the shorts get squeezed first.'


def main():
    """Write the entry where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
