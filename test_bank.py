def main():
    greeting = input("Greeting: ")
    amount = value(greeting)
    print(f"${amount}")


def value(greeting):
    normalized = greeting.lstrip().lower()
    if normalized.startswith("hello"):
        return 0
    elif normalized.startswith("h"):
        return 20
    else:
        return 100


if __name__ == "__main__":
    main()
from bank import value


def test_hello():
    assert value("hello") == 0
    assert value("Hello, Newman") == 0


def test_h_prefix():
    assert value("hey") == 20
    assert value("How you doing?") == 20


def test_other_greetings():
    assert value("What's up?") == 100
    assert value("123") == 100
