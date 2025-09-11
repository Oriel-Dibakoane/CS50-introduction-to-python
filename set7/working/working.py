import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    455
    pattern = r"^(\d{1,2})(?::(\d{2}))? (AM|PM) to (\d{1,2})(?::(\d{2}))? (AM|PM)$"
    match = re.fullmatch(pattern, s.strip())
    if not match:
        raise ValueError

    h1, m1, ap1, h2, m2, ap2 = match.groups()


    m1 = int(m1) if m1 is not None else 0
    m2 = int(m2) if m2 is not None else 0
    h1, h2 = int(h1), int(h2)


    if not (1 <= h1 <= 12 and 0 <= m1 < 60):
        raise ValueError
    if not (1 <= h2 <= 12 and 0 <= m2 < 60):
        raise ValueError

    start = to_24(h1, m1, ap1)
    end = to_24(h2, m2, ap2)

    return f"{start} to {end}"


def to_24(hour, minute, ampm):

    if ampm == "AM":
        if hour == 12:
            hour = 0
    elif ampm == "PM":
        if hour != 12:
            hour += 12
    return f"{hour:02}:{minute:02}"


if __name__ == "__main__":
    main()

