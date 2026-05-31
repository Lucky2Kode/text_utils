import re
import os


def _clear(path: str) -> None:
    if os.path.exists(path):
        open(path, "w").close()
        print(f"Cleared {path}")


def remove_indexing(input_path: str, output_path: str) -> None:
    _clear(output_path)

    with open(input_path, "r") as f:
        lines = f.readlines()

    cleaned = []
    for line in lines:
        stripped = re.sub(r"^\d+\.\s*", "", line)
        if stripped.strip():
            cleaned.append(stripped)

    with open(output_path, "w") as f:
        f.writelines(cleaned)

    print(f"Done. Output written to {output_path}")


if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(__file__))
    remove_indexing(
        os.path.join(root, "input", "skip-prefix-input.txt"),
        os.path.join(root, "output", "skip-prefix-output.txt"),
    )
