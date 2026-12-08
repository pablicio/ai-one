GENRES = ["MPB", "frevo", "jazz", "rock"]

# previous purchases of each customer, in the order of GENRES,
# and the genre of the record they bought next
CUSTOMERS = [
    ([5, 1, 0, 0], 0), ([0, 4, 1, 0], 1), ([1, 3, 0, 0], 1),
    ([0, 0, 3, 1], 2), ([4, 0, 1, 1], 0), ([0, 1, 0, 3], 3),
    ([1, 0, 4, 0], 2), ([3, 2, 0, 0], 0), ([3, 2, 0, 0], 1),
    ([1, 0, 2, 0], 0), ([0, 1, 3, 0], 2), ([4, 0, 0, 1], 3),
]


def groove(history):
    # Synapsys's system: 94% on the most-bought genre
    guess = history.index(max(history))
    return [0.94 if g == guess else 0.02 for g in range(4)]


def counting(history):
    # Caíque's system: proportions, plus one purchase in each
    total = sum(history) + 4
    return [(c + 1) / total for c in history]
