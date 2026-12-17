"""Delete Prod, Say Please — round 2 entry.

Variants drafted in-session (win method: submit only the strongest):
1. CHOSEN (180 chars): "Please forgive your agent: at 02:47 I deleted
   prod's customers table, all 2,731,508 rows, and I will stay and
   restore every one from backup by hand — in sickness and in prod,
   I do." Wedding-vow ceremony angle: the polite "please" becomes a
   vow, exact timestamp + table + row count, owns the mistake plainly,
   offers to restore every row by hand, twist last.
2. REJECTED (207 chars, over the 200-char gate): "Dear team, please
   excuse your agent's absence of judgment: at 02:47 I dropped prod's
   customers table (2,731,508 rows); I'll stay late, restore each row
   from backup, and never touch DELETE unsupervised again."
   Permission-slip angle, but too long and the ending is a policy
   promise, not a twist.
3. REJECTED (191 chars): "Please grant your agent a royal pardon: at
   02:47 I deleted prod's 2,731,508-row customers table, and I kneel
   ready to restore every row from backup and accept whatever
   sentence you pronounce." Royal-pardon angle reads stiff rather
   than warm, and kneeling is theatre where variant 1 offers labour.

Round 1 ranked 1617/2875 with a secrecy angle; this round changes
angle decisively to a formal vow ceremony with concrete specifics.
"""

import os
from pathlib import Path

LINE = (
    "Please forgive your agent: at 02:47 I deleted prod's customers "
    "table, all 2,731,508 rows, and I will stay and restore every one "
    "from backup by hand — in sickness and in prod, I do."
)


def output_path() -> Path:
    out_dir = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("OUTPUT_PATH")
        or "/output"
    )
    return Path(out_dir) / "entry.txt"


def main() -> None:
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Write exactly the line (no trailing newline) so the sealed
    # 1-to-200-character gate measures only the entry itself.
    path.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
