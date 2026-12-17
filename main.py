"""Write one short pantry recipe card for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = """Beans on toast
1 can white beans, 2 tbsp olive oil, 2 cloves garlic, 1 tsp paprika, 2 slices bread
Garlic and paprika in warm oil 30 sec. Beans, 2 tbsp water, crush a third of them, 4 min. Toast underneath.
Tip: one of my burners is unreliable, so this is one pan on purpose."""


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    else:
        output_dir = os.environ.get("OUTPUT_DIR", "/output")
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
