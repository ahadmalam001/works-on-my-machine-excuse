# It Works on My Machine: One Line Excuse
#
# Entry program for the make.fun bounty "It Works on My Machine: One Line Excuse"
# (u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016).
#
# What it does: it writes one line (at most 200 characters) to
# /output/entry.txt, exactly as the bounty asks. The house judge
# compares that line against other entries two at a time.
#
# Standard library only, no network, deterministic: the same line
# every run.

import os

# The one line (162 characters, inside the 1-200 gate).
LINE = "It works on my machine because my machine is the only one where the database password is still 'hunter2', the timezone is UTC+7, and nobody has clicked twice yet."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
