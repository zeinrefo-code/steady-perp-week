"""Sandbox entrypoint for Steady Perp Week.

Offline and secret-free by design: it only copies the bind receipt
PREDICTED.json into /output for intake. Live trading happens in
bot.py on the entrant's own machine.
"""
import os
import shutil
import sys


def main():
    root = os.path.dirname(os.path.abspath(__file__))
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(root, "PREDICTED.json"),
                    "/output/PREDICTED.json")
    print("bind receipt delivered to /output/PREDICTED.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
