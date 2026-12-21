"""One sleepy sentence, bargained with an alarm clock.

The program writes a single excuse to entry.txt in the output
directory (OUTPUT_DIR if set, otherwise /output).
"""

import os

# The plea itself: dream-me is already winning at work, so waking
# real-me would be a demotion. Kept well under the 200-char gate.
PLEA = (
    "Five more minutes, please - in my dream I'm already at work "
    "being praised, so waking me now would just make me late and "
    "unappreciated."
)

CHAR_CAP = 200


def deliver() -> None:
    if not 1 <= len(PLEA) <= CHAR_CAP:
        raise SystemExit(f"plea is {len(PLEA)} chars, cap is {CHAR_CAP}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(PLEA)
    print(f"wrote {len(PLEA)} characters to {target}")


if __name__ == "__main__":
    deliver()
