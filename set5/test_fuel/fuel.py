

def main():
    fraction = input("Fraction: ")
    try:
        percent = convert(fraction)
        print(gauge(percent))
    except (ValueError, ZeroDivisionError):
        print("Invalid input")


def convert(fraction: str) -> int:

    try:
        x, y = fraction.split("/")
        x = int(x)
        y = int(y)
    except (ValueError, AttributeError):
        raise ValueError("Invalid input, must be X/Y with integers")

    if y == 0:
        raise ZeroDivisionError("Denominator cannot be zero")
    if x < 0 or y < 0:
        raise ValueError("Numerator and denominator must be positive")
    if x > y:
        raise ValueError("Numerator cannot be greater than denominator")

    return round((x / y) * 100)


def gauge(percentage: int) -> str:

    if percentage <= 1:
        return "E"
    elif percentage >= 99:
        return "F"
    else:
        return f"{percentage}%"


if __name__ == "__main__":
    main()
