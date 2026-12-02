"""Write a one-line honest warning label for humans to /output/entry.txt.

The label is a single witty, painfully accurate warning label for the
box a human being would come in. The program writes the exact label
text as UTF-8 with no trailing newline, ready for the make.fun judge.
"""

ENTRY = "WARNING: Human. Requires sleep, food, and praise to function. Do not shake. Side effects include overthinking and replying 'haha' to everything."


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    # Write the label exactly as-is: no trailing newline, per the gate.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
