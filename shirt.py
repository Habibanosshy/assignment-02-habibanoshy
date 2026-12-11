import os
import sys
from PIL import Image, ImageOps

VALID_EXTS = (".jpg", ".jpeg", ".png")


def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    input_path = sys.argv[1]
    output_path = sys.argv[2]

    input_ext = os.path.splitext(input_path)[1].lower()
    output_ext = os.path.splitext(output_path)[1].lower()

    if input_ext not in VALID_EXTS:
        sys.exit("Invalid input")
    if output_ext not in VALID_EXTS:
        sys.exit("Invalid output")
    if input_ext != output_ext:
        sys.exit("Input and output have different extensions")

    try:
        photo = Image.open(input_path)
    except FileNotFoundError:
        sys.exit("Input does not exist")

    shirt = Image.open("shirt.png")
    fitted_photo = ImageOps.fit(photo, shirt.size)
    fitted_photo.paste(shirt, (0, 0), shirt)
    fitted_photo.save(output_path)


if __name__ == "__main__":
    main()
