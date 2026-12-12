"""Loading-screen tip entry for make.fun.

One sentence, second person, fake-helpful: a ride-hailing driver at
2:17am, a 40th passenger, a four-star rating for traffic the driver
does not control, and rent loading at dawn as the closing turn.

Writes the tip to entry.txt inside MAKEFUN_OUTPUT_DIR (default
/output). Stdlib only, deterministic.
"""

import os

TIP = (
    "Tip: at 2:17am, your 40th passenger will rate you four stars "
    "for traffic you don't control; wave anyway — rent loads at dawn."
)

# Bounty gate: one sentence, at most 25 words, 1-160 characters.
assert len(TIP.split()) <= 25, len(TIP.split())
assert 1 <= len(TIP) <= 160, len(TIP)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TIP + "\n")


if __name__ == "__main__":
    main()
