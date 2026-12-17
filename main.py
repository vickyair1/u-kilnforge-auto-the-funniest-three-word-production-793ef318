import os


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(
            "Database Achieved Sentience (its first query was for a lawyer)\n"
        )
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
