import csv
import sys


def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    try:
        with open(input_file, "r", encoding="utf-8", newline="") as infile:
            reader = csv.DictReader(infile)
            rows = []
            for row in reader:
                last, first = row["name"].split(", ")
                rows.append({
                    "first": first.strip(),
                    "last": last.strip(),
                    "house": row["house"].strip(),
                })
    except FileNotFoundError:
        sys.exit(f"Could not read {input_file}")

    with open(output_file, "w", encoding="utf-8", newline="") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=["first", "last", "house"])
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
