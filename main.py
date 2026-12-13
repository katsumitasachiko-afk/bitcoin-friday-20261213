"""Write the selected Bitcoin price call for make.fun."""

import os
from pathlib import Path


ENTRY = "Bitcoin $48,000 at the Fri 18 Dec 2026 UTC close: sellers defend the resistance that rejected Saturday's rebound."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
