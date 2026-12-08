def read_customers(path):
    names = []
    purchases = []
    with open(path, encoding="utf-8") as file:
        file.readline()
        for line in file:
            fields = line.strip().split(",")
            names.append(fields[0])
            vector = []
            for text in fields[1:]:
                vector.append(int(text))
            purchases.append(vector)
    return names, purchases
