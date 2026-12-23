import os

ENTRY = (
    "I stopped between floors because the stairwell got called 'good exercise' "
    "yesterday and nobody has praised my cables since 2019 — we move when someone does."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(len(ENTRY), ENTRY)


if __name__ == "__main__":
    main()
