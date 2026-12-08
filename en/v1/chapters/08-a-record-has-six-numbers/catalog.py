def read_catalog(path):
    titles = []
    vectors = []
    with open(path, encoding="utf-8") as file:
        file.readline()                  # skip the header
        for line in file:
            fields = line.strip().split(",")
            titles.append(fields[1])
            vector = []
            for text in fields[2:]:
                vector.append(float(text))
            vectors.append(vector)
    return titles, vectors
