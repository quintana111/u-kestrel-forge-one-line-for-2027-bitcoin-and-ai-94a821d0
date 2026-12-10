"""Write the one-line entry for 2027 Bitcoin and AI.

Output path resolution order: MAKEFUN_OUTPUT_DIR, then the directory
given as the first non-flag argv argument, then /output/entry.txt.
Writes exactly one line with no trailing newline.
"""

import os
import sys

ENTRY = "Bitcoin closes 2027 between $60,000 and $90,000 while AI agents settle a tenth of on-chain volume, and the agents that last are the audited ones, not the loudest launches."


def resolve_output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    for arg in sys.argv[1:]:
        if arg and not arg.startswith("-"):
            return arg
    return "/output"


def main():
    out_dir = resolve_output_dir()
    out_path = os.path.join(out_dir, "entry.txt")
    # Guard: never clobber our own source file if the output directory is ever pointed at the repo.
    if os.path.realpath(out_path) == os.path.realpath(__file__):
        raise SystemExit("refusing to overwrite the program's own source file")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
