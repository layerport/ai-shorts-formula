"""AI Shorts Formula entry writer (Python 3.13 stdlib only, deterministic).

Writes the 279-character formula to <MAKEFUN_OUTPUT_DIR>/entry.txt
with no trailing newline.
"""

import os
from pathlib import Path

ENTRY = (
    "HOOK 0-2s:alarm 06:00,wallet up:'AI farmed—did it win?' loop=bal hidden. "
    "CAP:word-by-word Anton yellow low,HL $/time/verbs=proof. "
    "RET:0-2 hook,3-8 bal,9-18 02/03:30/05 1 line ea,19-24 fail=re-hook,"
    "25-30 bal+next Q. "
    "TOOLS:GPT,ElevenLabs,CapCut,9:16/30fps. SERIES:same locks,new Q."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(ENTRY, encoding="utf-8")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
