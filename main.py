"""The router goes dark and the room comes back.

Thirty unplugged seconds are just long enough to meet the
people sharing the sofa, and short enough to escape them.
"""

from pathlib import Path

PLAN = "When the Wi-Fi dies, I unplug the router, set a kitchen timer for thirty seconds, and use the silence to introduce myself to the people on my sofa before the blinking lights restore our separate lives."
CEILING = 240  # gate ceiling for this plan


def announce() -> None:
    if not 1 <= len(PLAN) <= CEILING:
        raise ValueError(len(PLAN))
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            destination = folder / "entry.txt"
            destination.write_text(PLAN + "\n", encoding="utf-8")
            print(f"announced in {destination} ({len(PLAN)} chars)")
            return
        except OSError:
            continue
    raise RuntimeError("the backup plan had nowhere to go")


if __name__ == "__main__":
    announce()
