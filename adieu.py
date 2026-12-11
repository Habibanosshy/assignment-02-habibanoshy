import inflect


def main():
    p = inflect.engine()
    names = []

    try:
        while True:
            name = input("Name: ")
            names.append(name)
    except EOFError:
        pass

    print()
    print(f"Adieu, adieu, to {p.join(names)}")


if __name__ == "__main__":
    main()
