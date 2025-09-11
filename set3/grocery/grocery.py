# grocery.py

def grocery():
    groceries = {}

    try:
        while True:
            item = input().strip().lower()
            if item:
                groceries[item] = groceries.get(item, 0) + 1
    except EOFError:

        pass


    for item in sorted(groceries.keys()):
        print(f"{groceries[item]} {item.upper()}")

if __name__ == "__main__":
    grocery()
