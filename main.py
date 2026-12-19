import os

LINE = (
    "My sister said make her 9-year-old admin to fix a family chat typo; "
    "I did at 8:14pm, by 8:31 Grandma was out, we were Tax Fraud, rent due."
)


def write_to(path):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


def main():
    targets = []
    output_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if output_dir:
        targets.append(os.path.join(output_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join(".", "output", "entry.txt"))

    seen = set()
    unique_targets = []
    for target in targets:
        key = os.path.normpath(target)
        if key not in seen:
            seen.add(key)
            unique_targets.append(target)

    for target in unique_targets:
        try:
            write_to(target)
        except Exception:
            pass


if __name__ == "__main__":
    main()
