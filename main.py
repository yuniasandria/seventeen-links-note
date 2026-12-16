import os

# One formula plus example, 164 characters and 29 words, inside the gate.
TEXT = (
    "Formula: [Name], I found [number] [specific problem] on [page] "
    "— send the list? Example: Ben, I found 17 broken checkout links "
    "on your pricing page — send the list?"
)


def main():
    out = os.environ.get("ENTRY_OUT") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
