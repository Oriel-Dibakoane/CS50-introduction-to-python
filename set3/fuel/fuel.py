def fuel_gauge():

    while True:
        fraction = input("Fraction: ")

        try:
            numerator, denominator = map(int, fraction.split("/"))
            percentage = round((numerator / denominator) * 100)

            if numerator > denominator or denominator == 0:
                raise ValueError
            if numerator < 1 and numerator < denominator:
                raise ValueError
            if percentage <= 1:
                print("E")
            elif percentage >= 99:
                print("F")
            else:
                print(f"{percentage}%")
            break

        except (ValueError, ZeroDivisionError):
            pass
fuel_gauge()
