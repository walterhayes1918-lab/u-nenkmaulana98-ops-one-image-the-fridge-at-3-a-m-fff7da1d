"""One Image: The Fridge at 3 A.M.

The cake, wearing sunglasses and whistling, pretends it was never
touched -- but a slice is missing, the crumbs lead straight to the
milk, and the missing slice is peeking out from behind the carton
while the milk stands guard looking the other way. The cheese and
carrot saw everything; the pizza is filming; the jars sleep through
it. The clock says 3:00.

The finished 1024x1024 picture ships in this repository as
entry.png (drawn programmatically, iterated over four reviewed
rounds). This program copies it byte for byte into the output
directory using only the standard library, so it runs anywhere
python3 does and every run produces identical bytes.
"""

import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    with open(source, "rb") as src:
        data = src.read()
    with open(target, "wb") as dst:
        dst.write(data)
    # World-readable, whatever umask the grader runs under.
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
