import random

def get_positive_int(prompt):

    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
        except ValueError:
            pass


def game():

    n = get_positive_int("Level: ")


    target = random.randint(1, n)

    while True:
        guess = get_positive_int("Guess: ")

        if guess < target:
            print("Too small!")
        elif guess > target:
            print("Too large!")
        else:
            print("Just right!")
            break


if __name__ == "__main__":
    game()

