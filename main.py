"""Write one self-incriminating bug-report subject line to /output/entry.txt."""

import os

LINE = (
    "Password manager locked me out because I saved the master password "
    "inside it, under 'IF LOCKED OUT, READ THIS'"
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Local fallback when /output is not writable outside the grader.
        local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local_dir, exist_ok=True)
        with open(os.path.join(local_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
