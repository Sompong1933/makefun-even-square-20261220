#!/usr/bin/env python3
"""First-to-Pass Even-Square Sum.

Reads the single ``/input/<id>.in`` file, sums the squares of every even
integer in it (exact big-integer arithmetic), and writes the decimal
result plus a trailing LF to ``/output/<id>.out``.

Input: one line of 1..500,000 space-separated integers, each up to 1000
digits with an optional minus sign, line at most 5 MB.  Zero and negative
evens count; if there are no evens the answer is 0.

Speed notes:
  * The whole file is read as bytes and split once.
  * Parity is decided from the last byte of each token only -- ASCII
    digits '0'..'9' are 48..57, so an even digit has an even byte value.
  * ``int()`` conversion (the expensive step for 1000-digit tokens) is
    paid only for even tokens; odd tokens are skipped untouched.
"""

import os
import sys

# Tokens are <= 1000 digits, well under the default 4300-digit cap, but
# raise it anyway so a sum with many digits can always be printed.
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(1_000_000)


def solve(data: bytes) -> int:
    """Return the sum of squares of the even integers in *data*.

    A list comprehension first keeps only the even tokens (parity from
    the last byte: ASCII digits '0'..'9' are 48..57, so an even digit
    has an even byte value), then a generator feeds ``sum`` so no
    intermediate list of squared big ints is ever built.  Empty input
    naturally yields 0.
    """
    evens = [token for token in data.split() if not token[-1] & 1]
    return sum(int(token) ** 2 for token in evens)


def main() -> None:
    input_dir = os.environ.get("INPUT_DIR", "/input")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")

    names = [n for n in os.listdir(input_dir) if n.endswith(".in")]
    if not names:
        # Fall back to any regular file present in the input directory.
        names = [
            n
            for n in os.listdir(input_dir)
            if os.path.isfile(os.path.join(input_dir, n))
        ]
    if not names:
        raise SystemExit(f"no input file found in {input_dir!r}")
    names.sort()
    in_name = names[0]
    stem = in_name[:-3] if in_name.endswith(".in") else in_name

    with open(os.path.join(input_dir, in_name), "rb") as fh:
        data = fh.read()

    result = solve(data)

    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, stem + ".out")
    with open(out_path, "wb") as fh:
        fh.write(str(result).encode("ascii"))
        fh.write(b"\n")


if __name__ == "__main__":
    main()
