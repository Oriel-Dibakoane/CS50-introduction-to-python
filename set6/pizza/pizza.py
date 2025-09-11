import sys
import csv
from tabulate import tabulate
import os

def pizza():

    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    filename = sys.argv[1]


    if not filename.lower().endswith(".csv"):
        sys.exit("Not a CSV file")


    if not os.path.isfile(filename):
        sys.exit("File does not exist")

    try:
        with open(filename, "r", newline="") as file:
            reader = csv.reader(file)
            table = list(reader)

        headers = table[0]   # First row = header
        rows = table[1:]     # Rest = data

        print(tabulate(rows, headers, tablefmt="grid"))

    except Exception:
        sys.exit("File could not be read")


if __name__ == "__main__":
    pizza()

