def main():
    text = input("Input: ")
    print("Output:", shorten(text))


def shorten(word):
    vowels = "aeiouAEIOU"
    return "".join(char for char in word if char not in vowels)


if __name__ == "__main__":
    main()
from twttr import shorten


def test_lowercase():
    assert shorten("twitter") == "twttr"


def test_uppercase():
    assert shorten("TWITTER") == "TWTTR"


def test_mixed_case():
    assert shorten("TwItTeR") == "TwtTR"


def test_numbers():
    assert shorten("CS50") == "CS50"


def test_punctuation():
    assert shorten("What's your name?") == "Wht's yr nm?"
