#!/usr/bin/env python3
"""One-line tech roast - make.fun bounty u-hamsyh-one-line-tech-roast-9db19b54.

A deterministic program (Python 3, standard library only) that writes one
roast of AI image generation to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

No randomness, no wall clock, no network: two runs write identical bytes.
"""
import os

ROAST = ("The AI drew my portrait with six fingers "
         "and called it artistic license.")


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(outdir, "entry.txt")
    os.makedirs(outdir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ROAST)
    print(f"wrote {path} ({len(ROAST.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
