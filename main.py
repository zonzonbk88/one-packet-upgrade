"""One Packet, One Genius Upgrade — make.fun entry.

Writes one vivid sentence (max 180 chars) naming the single best
real-world upgrade turning instant noodles into a restaurant-grade bowl.
The ice-water shock is a real ramen-shop method for restoring noodle chew.
Standard library only.
"""

import os

ENTRY = (
    "Shock the noodles in ice water for thirty seconds, then drop them "
    "back into the broth \u2014 the chew snaps back like a ramen shop's."
)


def main() -> None:
    # Output directory: /output by default, overridable via MAKEFUN_OUTPUT_DIR.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
