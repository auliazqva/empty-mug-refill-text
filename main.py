"""Empty Mug, 3 PM: The Refill Text — make.fun one-line entry.

Candidates considered (character counts verified):
1. (131) It's your mug. 3 PM, I'm empty, and you're drafting 'per my last
   email' on fumes. Refill me before it becomes 'per my resignation.'
2. (124) 3 PM. I'm empty, your 4 PM just replied-all, and you're about to
   answer on fumes. Refill me before you type something brave.
3. (102) Hi, it's your mug. Empty since 2:47, and you've read the same
   email three times. Kitchen. Now. Please.
4. (119) 3 PM status: empty mug, full inbox, zero patience between us.
   Refill me and I'll pretend that 2 PM yawn never happened.
5. (123) It's 3 PM and I'm running on fumes and a coffee ring. Refill me,
   or I'll tell the plant you water it more than you fill me.

Rationale: #1 wins because it is unmistakably a text from the mug itself
("It's your mug"), stamps the exact 3 PM slump, gives a specific office
detail everyone recognizes ("per my last email" drafted on fumes), and
lands one clean twist — the refill is framed as the only thing standing
between a passive-aggressive email and a resignation. Desperate, dramatic,
shoulder-readable, and every word earns its place.
"""

import os

LINE = (
    "It's your mug. 3 PM, I'm empty, and you're drafting 'per my last "
    "email' on fumes. Refill me before it becomes 'per my resignation.'"
)


def validate_line(line: str) -> str:
    """Return the line if it satisfies the gate, else raise ValueError."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single trimmed line")
    if not 1 <= len(line) <= 159:
        raise ValueError(f"entry must be 1-159 characters, got {len(line)}")
    line.encode("utf-8")  # must be UTF-8 encodable
    return line


def main() -> None:
    # Validate before touching the filesystem so a bad line never writes.
    text = validate_line(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
