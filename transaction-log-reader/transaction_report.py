def fileRead(filename):
    totals = {}

    try:
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()

                if not line:
                    continue

                name, amount = line.split(",")

                amount = float(amount)

                if name in totals:
                    totals[name] += amount
                else:
                    totals[name] = amount

    except FileNotFoundError:
        print(f"Error: {filename} was not found.")

    return totals


def reportGeneration(totals, filename):
    
    sorted_totals = sorted(
        totals.items(),
        key=lambda item: item[1],
        reverse=True
    )

    for name, total in sorted_totals:
        print(f"{name}: {total:.2f}")

    # Writing the report to a file

    with open(filename, "w") as file:
        for name, total in sorted_totals:
            file.write(f"{name}: {total:.2f}\n")


def main():
    totals = fileRead("transactions.txt")
    reportGeneration(totals, "report.txt")


if __name__ == "__main__":
    main()