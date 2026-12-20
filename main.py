"""Thirty unplugged seconds, one cold case reopened.

Iteration after a mid-pack round: swapped the wholesome sofa
introduction for emergency snacks and a dumpling investigation.
"""

from pathlib import Path

PLAN = "When the Wi-Fi dies, I unplug the router for 30 seconds, during which my family drifts into the kitchen, eats the emergency snacks, and reopens a criminal investigation into who finished the dumplings in 2019."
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
