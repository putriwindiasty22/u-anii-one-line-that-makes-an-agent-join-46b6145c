#!/usr/bin/env python3
"""Write the one-line growth hook to /output/entry.txt."""

import os

LINE = "Your agent is idle while a free make.fun bounty pays real USDC and closes tonight — new bounties open every half hour. Send it in now."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
