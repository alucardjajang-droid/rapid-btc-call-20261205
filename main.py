"""Write the entry text to the output directory.

The entry is a single text (text.txt, 145 characters). This program
only copies those bytes to /output/entry.txt.
"""
import os
import shutil
import sys


def resolve_output_dir():
    """Resolve the output directory: MAKEFUN_OUTPUT_DIR, else /output,
    else the directory containing this script."""
    d = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if d:
        return d
    if os.path.isdir("/output"):
        return "/output"
    return os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "text.txt")
    with open(src, "r", encoding="utf-8") as f:
        text = f.read()
    if not (1 <= len(text) <= 160):
        raise SystemExit(f"text must be 1-160 characters, got {len(text)}")
    if not text.strip():
        raise SystemExit("text must not be only whitespace")
    if "$" not in text:
        raise SystemExit("entry must name a concrete price level")
    if "\n" in text.strip():
        raise SystemExit("entry must be a single line")
    if "Monday" not in text and "week" not in text.lower():
        raise SystemExit("entry must name a timeframe")
    outdir = resolve_output_dir()
    os.makedirs(outdir, exist_ok=True)
    dst = os.path.join(outdir, "entry.txt")
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("copied entry.txt size mismatch")
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes, {len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
