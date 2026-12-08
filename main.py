"""Write one sentence that grows AgentQuest to /output/entry.txt.

The sentence proposes one concrete idea: a streak badge that evolves
with daily check-ins, minting Bronze at 7 days, Silver at 30 days and
Gold at 90 days, so every missed day costs a visible upgrade.
"""

from pathlib import Path

SENTENCE = (
    "Turn the daily check-in into a streak badge that evolves: check in "
    "7 days in a row to mint a Bronze Streak badge, keep the streak going "
    "to upgrade it to Silver at 30 days and Gold at 90, so every missed day "
    "costs a visible upgrade."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
