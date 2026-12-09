"""Entry for make.fun competition u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993.

Writes one text to /output/entry.txt (gate: 180 chars).
"""
import os

LINE = "Drop the noodles, crack in an egg, and finish with chilli oil, a squeeze of lime and the spring onions you swore you'd use before they died in the drawer."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
