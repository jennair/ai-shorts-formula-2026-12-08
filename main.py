#!/usr/bin/env python3
"""Best AI Shorts Formula — make.fun entry.

Writes a compact formula (at most 280 characters) that locks hook, caption
and retention for AI-made short videos. Pure standard library, no network,
deterministic output.
Output: 265 characters, under the 280-character cap.
"""

import os

LINE = (
    "Hook (0-3s): one surprising claim on screen. Body: one idea, one cut "
    "every 2-3s, captions for every word spoken. Payoff (last 5s): the twist "
    "or the answer. Loop: end on the opening question so it replays. If "
    "retention dips before 3s, rewrite the hook, not the edit."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
