"""Write one short cold-email formula text for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "4:52 Friday, eleven prospects, one formula: three subject lines short enough for a locked phone, an opener quoting what the prospect shipped last week, one ask for fifteen minutes, a follow-up queued for day three. The sent folder closes at five."


def output_dir() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    if "OUTPUT_DIR" in os.environ:
        return os.environ["OUTPUT_DIR"]
    return "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = Path(output_dir())
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
