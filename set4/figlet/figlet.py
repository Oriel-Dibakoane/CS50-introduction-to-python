import sys
import random
import pyfiglet

def figlet():
    figlet = pyfiglet.Figlet()
    fonts = figlet.getFonts()


    if len(sys.argv) == 1:

        font = random.choice(fonts)

    elif len(sys.argv) == 3:
        
        if sys.argv[1] not in ["-f", "--font"]:
            sys.exit("Invalid usage")

        if sys.argv[2] not in fonts:
            sys.exit("Invalid usage")

        font = sys.argv[2]

    else:
        sys.exit("Invalid usage")


    text = input("Input: ")


    figlet.setFont(font=font)
    print("Output:")
    print(figlet.renderText(text))

if __name__ == "__main__":
    figlet()
