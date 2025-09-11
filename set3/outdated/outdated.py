
import sys

def outdated():
    months = [
        "January", "February", "March", "April", "May", "June", "July", "August",
        "September", "October", "November", "December"
    ]

    while True:
        date_input = input("Date: ").strip()

        if "/" in date_input:
            try:
                month, day, year = map(int, date_input.split("/"))
                if 1 <= month <= 12 and 1 <= day <= 31:
                    print(f"{year}-{month:02}-{day:02}")
                    sys.exit(0)
            except ValueError:
                pass

        else:
            try:
                month_str, day_year = date_input.split(" ", 1)
                day, year = day_year.split(",", 1)
                month = months.index(month_str.capitalize()) + 1
                day = int(day.strip())
                year = int(year.strip())
                if 1 <= month <= 12 and 1 <= day <= 31:
                    print(f"{year}-{month:02}-{day:02}")
                    sys.exit(0)
            except (ValueError, IndexError):
                pass

        print("Invalid date. Please enter a valid date.")

outdated()
