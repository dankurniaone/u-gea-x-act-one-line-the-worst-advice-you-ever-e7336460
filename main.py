import os

ENTRY = (
    '"Never lend family money, just give it," Dad said; '
    "I gave cousin Marco $800 for rent, and he bought a jet ski named Rent."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
