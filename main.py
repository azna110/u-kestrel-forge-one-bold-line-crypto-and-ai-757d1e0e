"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction for crypto and AI
in 2027 to /output/entry.txt.
"""

import os

LINE = (
    "By December 2027, AI agents paying each other machine-to-machine "
    "will move more crypto than all human traders combined, and the "
    "largest DAO on-chain will have zero human members."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
