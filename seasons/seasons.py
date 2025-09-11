from datetime import date, datetime
import sys
import inflect


def main():
    birth_str = input("Date of Birth: ")
    try:
        birth_date = datetime.strptime(birth_str, "%Y-%m-%d").date()
    except ValueError:
        print("Invalid date format")
        sys.exit(1)

    minutes_old = calculate_minutes(birth_date)
    words = number_to_words(minutes_old)
    print(words.capitalize() + " minutes")


def calculate_minutes(birth_date: date) -> int:
    today = date.today()
    delta = today - birth_date
    minutes = delta.days * 24 * 60
    return round(minutes)


def number_to_words(n: int) -> str:
    p = inflect.engine()
    words = p.number_to_words(n, andword="", group=1)
    return words


if __name__ == "__main__":
    main()

