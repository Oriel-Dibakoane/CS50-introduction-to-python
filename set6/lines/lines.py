import sys
import os

def main():
    
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    filename = sys.argv[1]

    if not filename.endswith(".py"):
        sys.exit("Not a Python file")


    if not os.path.isfile(filename):
        sys.exit("File does not exist")

    try:
        with open(filename, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except Exception:
        sys.exit("Could not read file")

    count = 0
    for line in lines:
        stripped = line.strip()
        if stripped == "":
            continue

        if stripped.startswith("#"):
            continue

        count += 1

    print(count)


if __name__ == "__main__":
    main()

