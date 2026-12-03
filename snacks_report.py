def main():
    rows = []    # list of valid rows: [name, snack, amount]
    sold = {}    # name -> amount
    kinds = {}   # snack -> list of names

    try:
        with open("snacks.txt") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                fields = line.split(",")
                try:
                    name = fields[0]
                    snack = fields[1]
                    amount = int(fields[2])
                except (ValueError, IndexError):
                    continue
                rows.append([name, snack, amount])
                sold[name] = amount
                if snack not in kinds:
                    kinds[snack] = []
                kinds[snack].append(name)
    except FileNotFoundError:
        print("File not found.")
        return

    # 3.a
    print(len(rows))
    print("Sold:", sold)
    print("Kinds:", kinds)
    print(len(kinds.get("chips", [])))

    # 3.b
    with open("big.txt", "w") as out:
        for row in rows:
            if row[2] >= 3:
                out.write(row[0] + "\n")


main()
