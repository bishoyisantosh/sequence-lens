"""Two to sixty integer terms.

Run python app.py --demo or python app.py < input.txt
Example input:
1 4 9 16
"""
import sys


EXAMPLE = "1 4 9 16"


def require(condition):
    if not condition:
        raise ValueError("Check input range or format")


def report(raw):
    require(raw.strip())
    words = raw.split()
    row = list(map(int, words))
    require(2 <= len(row) <= 60)
    depth = 0
    while row:
        print("Order", depth, ":", *row)
        if len(set(row)) == 1:
            break
        row = [b-a for a,b in zip(row,row[1:])]
        depth += 1


if __name__ == "__main__":
    if sys.argv[1:] == ["--help"]:
        print(__doc__)
    else:
        try:
            report(EXAMPLE if sys.argv[1:] == ["--demo"] else sys.stdin.read())
        except (ValueError, ArithmeticError, IndexError, RecursionError):
            sys.exit("Invalid input. Run python app.py --help for an example.")
