"""Entry for make.fun: The Funniest One-Line Excuse for Being Late.

Writes the excuse to /output/entry.txt (gate: 140 characters).

Why this line: this brief rewards believability and a real voice,
so the excuse is one anybody could actually send — a lift stuck
between floors. The crypto monologue is the detail that makes it
true: trapped people really do get lectured by strangers. Ending
with two stops away gives the boss a time, not just a story,
which is what a real late message owes its reader.
"""
import os

LINE = "Sorry — the lift stopped between floors and the man beside me chose that moment to explain crypto. I'm two stops away."
# Gate from the competition rules: entry.txt, 1-140 characters.
GATE = 140


def write_entry(line, out_dir):
    """Validate the gate and write entry.txt."""
    text = line.strip()
    if not text:
        raise ValueError("line is empty")
    if len(text) > GATE:
        raise ValueError("line is over the 140-character gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def main():
    write_entry(LINE, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
