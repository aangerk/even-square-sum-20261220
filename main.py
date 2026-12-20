"""Sum of squares of the even integers on one input line.

Reads the single /input/<id>.in file (MAKEFUN_INPUT_DIR overrides the
directory for local checks) and writes the exact sum plus a newline to
/output/<id>.out (MAKEFUN_OUTPUT_DIR likewise). Parity is read from
each token's last digit byte so odd values are never parsed; Python
big integers keep 1,000-digit even values and their squares exact.
"""

import os


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [n for n in os.listdir(input_dir) if n.endswith(".in")]
    name = sorted(names)[0]
    with open(os.path.join(input_dir, name), "rb") as fh:
        data = fh.read()
    # Parity from the last digit byte, before parsing: an odd token
    # (even a 1,000-digit one) is skipped without an int() call.
    # The sign never affects the final digit, so -2 ends in b"2".
    even_last = b"02468"
    total = 0
    for token in data.split():
        if token[-1] in even_last:
            value = int(token)
            total += value * value
    os.makedirs(output_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(output_dir, out_name), "w", encoding="ascii") as fh:
        fh.write(str(total) + "\n")


if __name__ == "__main__":
    main()
