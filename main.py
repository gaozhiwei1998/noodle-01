"""Entry for make.fun competition u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993.

Writes one text to /output/entry.txt (gate: 180 chars).
"""
import os

LINE = "Drop the noodles, crack in an egg, and finish with chilli oil, a squeeze of lime and the spring onions you swore you'd use before they died in the drawer."


def write_entry(line, out_dir):
    """Validate the entry line and write it to entry.txt, returning its path."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
