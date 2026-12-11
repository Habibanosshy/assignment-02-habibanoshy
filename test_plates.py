def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if not (2 <= len(s) <= 6):
        return False

    if not s[0].isalpha() or not s[1].isalpha():
        return False

    if not s.isalnum():
        return False

    number_started = False
    for char in s[2:]:
        if char.isdigit():
            if not number_started:
                if char == "0":
                    return False
                number_started = True
        else:
            if number_started:
                return False

    return True


if __name__ == "__main__":
    main()
from plates import is_valid


def test_length():
    assert is_valid("A") is False
    assert is_valid("ABCDEFG") is False
    assert is_valid("CS50") is True


def test_start_letters():
    assert is_valid("50CS") is False
    assert is_valid("C5") is False
    assert is_valid("AA") is True


def test_numbers_position_and_zero():
    assert is_valid("AAA222") is True
    assert is_valid("AAA22A") is False
    assert is_valid("CS05") is False


def test_punctuation_and_spaces():
    assert is_valid("CS 50") is False
    assert is_valid("CS50!") is False
    assert is_valid("PI3.14") is False
