"""CSV column count: fields per line under the brief's quote scanner.

The scanner toggles an in-quotes flag at every double-quote, except that a
doubled double-quote inside quotes is consumed as one literal quote and
leaves the flag on.  That exception changes nothing for comma counting:
the two quotes of a doubled pair have no comma between them, and toggling
twice (on->off->on) lands on the same flag state as consuming both.  So
every double-quote effectively toggles the flag, which means the commas
that are field boundaries are exactly the commas in the even-indexed
pieces of the line split at double-quotes (piece 0 is outside quotes,
piece 1 inside, piece 2 outside, and so on).

Working on bytes keeps this exact for any UTF-8 content: the only bytes
that matter are LF (0x0A), comma (0x2C) and double-quote (0x22), and none
of those byte values can occur inside a multi-byte UTF-8 sequence.  Lines
are split on LF only, so other separator/control characters (VT, FF,
U+0085, U+2028, NUL, a BOM, ...) stay inside their line, as required.
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def count_fields(line):
    """Field count of one line (without its LF): boundaries + 1."""
    if b'"' not in line:
        return line.count(b",") + 1
    pieces = line.split(b'"')
    boundaries = 0
    for piece in pieces[::2]:
        boundaries += piece.count(b",")
    return boundaries + 1


# Pre-encoded "count\n" for the common small counts: a 500,000-line file
# is mostly tiny counts, and reusing these bytes avoids a str/encode and a
# second list append for every line.
_SMALL_COUNTS = [str(i).encode("ascii") + b"\n" for i in range(1025)]


def solve(data):
    """Whole input file bytes -> whole output file bytes."""
    if not data:
        return b""
    lines = data.split(b"\n")
    if data.endswith(b"\n"):
        # The piece after the final LF is not a line; every real line,
        # including a trailing empty one, is already in the list.
        lines.pop()
    out = []
    append = out.append
    small = _SMALL_COUNTS
    for line in lines:
        if b'"' not in line:
            count = line.count(b",") + 1
        else:
            count = 1
            for piece in line.split(b'"')[::2]:
                count += piece.count(b",")
        if count < 1025:
            append(small[count])
        else:
            append(str(count).encode("ascii") + b"\n")
    return b"".join(out)


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or INPUT_DIR
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or OUTPUT_DIR
    names = [name for name in os.listdir(input_dir) if name.endswith(".in")]
    name = names[0]
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()
    result = solve(data)
    os.makedirs(output_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(output_dir, out_name), "wb") as handle:
        handle.write(result)


if __name__ == "__main__":
    main()
