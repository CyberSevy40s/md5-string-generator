#!/usr/bin/env python3
"""
task.py — Generate a random string whose MD5 begins with a given first byte,
then save the string to a file.

Default values:
  - length of random string = 10
  - first MD5 byte = 0x00
  - output file = randomfile.txt

Examples:
  python task.py
  python task.py -m 0a
  python task.py -m bb -n 23
  python task.py -m fa -n 40 -f out.txt
"""

import argparse     # read command-line arguments
import hashlib      # compute MD5 hash
import secrets      # secure random generator
import string       # letters and digits
from pathlib import Path  # write the output file

# Characters used in the random string: A-Z and 0-9 (matches the examples)
CHARSET = string.ascii_uppercase + string.digits

def parse_prefix(raw: str) -> str:
    """
    Normalize the input for the first MD5 byte and return 2 hex digits (lowercase).
    Accepts: "0a", "0A", "fa", "0x0a", "0XFA", "a"
    Returns: "0a", "fa", "bb", etc.
    """
    if raw is None:
        return "00"
    s = raw.strip().lower()
    # allow "0x" prefix
    if s.startswith("0x"):
        s = s[2:]
    # if user gave only 1 hex digit, pad with a leading 0
    if len(s) == 1:
        s = "0" + s
    # must be exactly 2 hex digits now
    if len(s) != 2:
        raise ValueError("First MD5 byte must be 1–2 hex digits (e.g., 0a, bb, fa).")
    # validate hex
    int(s, 16)
    return s

def gen_random_string(n: int) -> str:
    """
    Generate a random string of length n using A-Z and 0-9.
    """
    return "".join(secrets.choice(CHARSET) for _ in range(n))

def main():
    # Define command-line arguments
    parser = argparse.ArgumentParser(
        description="Generate random string whose MD5 starts with a given byte"
    )
    parser.add_argument("-n", "--length", type=int, default=10,
                        help="Length of the random string (default: 10)")
    parser.add_argument("-m", "--md5-first-byte", default="0x00",
                        help="First MD5 byte in hex (default: 0x00), e.g., 0a, bb, fa")
    parser.add_argument("-f", "--file", default="randomfile.txt",
                        help="Output file to save the string (default: randomfile.txt)")
    args = parser.parse_args()

    # Normalize the desired MD5 prefix (2 hex digits)
    prefix = parse_prefix(args.md5_first_byte)

    # Validate length
    if args.length <= 0:
        raise ValueError("Length must be a positive integer.")

    attempts = 0  # how many random tries we needed
    while True:
        attempts += 1
        # 1) Make a random string
        s = gen_random_string(args.length)
        # 2) Compute MD5 hash of the string
        h = hashlib.md5(s.encode("utf-8")).hexdigest()
        # 3) Check if hash starts with the chosen two hex digits
        if h.startswith(prefix):
            # 4) Save the string to the output file (one line)
            Path(args.file).write_text(s + "\n", encoding="utf-8")
            # 5) Print result in the required format
            print(f"[+] Got in {attempts} : {h} {s}")
            break

if __name__ == "__main__":
    main()


