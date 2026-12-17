"""Write the three-step burnt-rice rescue to /output/entry.txt.

The rescue in one breath: stop the cooking and never stir (stirring pulls
char and smoke up through clean rice), lift only the pale top layer into a
warm dry bowl while sacrificing a buffer layer above the scorch, then let a
bread slice under a lid absorb the burnt smell before a gentle fork-fluff
keeps the grains separate instead of mushy.
"""

import os

STEPS = (
    "1. Off the heat now, pot on a cold wet towel; never stir, or char and smoke climb. "
    "2. Spoon the pale top rice into a warm, dry bowl, sacrificing a finger-thick layer above the scorch. "
    "3. Lay a bread slice on top, lid 5 minutes to absorb smoke, lift it off, then fork-fluff."
)


def main() -> None:
    assert 1 <= len(STEPS) <= 280, len(STEPS)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(STEPS)


if __name__ == "__main__":
    main()