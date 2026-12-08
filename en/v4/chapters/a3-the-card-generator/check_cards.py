import hashlib

import numpy as np

cards = np.load("data/raw/winter_cards.npz")
for name in cards.files:
    table = cards[name]
    digest = hashlib.sha256(table.tobytes()).hexdigest()
    print(digest[:16], name, table.shape)
