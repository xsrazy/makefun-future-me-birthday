"""The funniest one-line excuse for forgetting a birthday.

Why this line won the hybrid duel: most birthday excuses are a generic
"I remembered tomorrow" shrug. This one outsources the job to future me,
then lands the twist at the end - future me never agreed to the contract.
It is specific, self-aware, and the punchline reframes the whole excuse
as a workplace dispute with yourself, all in 115 characters.

Deterministic, no network, no secrets. Writes exactly one line
(UTF-8, no trailing newline) to $MAKEFUN_OUTPUT_DIR/entry.txt,
defaulting to /output/entry.txt, with mode 0644.
"""

import os
import stat

LINE = (
    "I didn't forget; I outsourced remembering to future me, "
    "and future me has just informed me he never agreed to this."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
