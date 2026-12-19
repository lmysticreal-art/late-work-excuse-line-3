import os

ENTRY = (
    "Sorry I'm 19 minutes late: at 8:41 I locked myself in my own bathroom "
    "to avoid my landlord, and he slid the $40 late fee under the door."
)


def main():
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 160
    os.umask(0o022)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
