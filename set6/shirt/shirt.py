import sys
import os
from PIL import Image, ImageOps

def shirt():

    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    valid_exts = [".jpg", ".jpeg", ".png"]


    input_ext = os.path.splitext(input_file)[1].lower()
    output_ext = os.path.splitext(output_file)[1].lower()

    if input_ext not in valid_exts or output_ext not in valid_exts:
        sys.exit("Invalid output")

    if input_ext != output_ext:
        sys.exit("Input and output have different extensions")


    if not os.path.isfile(input_file):
        sys.exit("Input does not exist")

    try:

        with Image.open(input_file) as im, Image.open("shirt.png") as shirt:

            im = ImageOps.fit(im, shirt.size)
            # Paste shirt on top (shirt has transparency)
            im.paste(shirt, mask=shirt)

            im.save(output_file)

    except FileNotFoundError:
        sys.exit("Input does not exist")


if __name__ == "__main__":
    shirt()
