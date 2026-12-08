from shop import generate_shop, genre
from recommend import recommend, similarities

records, purchases = generate_shop(2027)
train = [c[:-1] for c in purchases]
sim = similarities(train, len(records))


def by_genre(lst):
    names = [genre(records[d]) for d in lst]
    genres = ["frevo", "funk", "viola", "jazz"]
    return [(g, names.count(g)) for g in genres]


c = train[1]
print("bought:      ", by_genre(c))
print("recommended: ", by_genre(recommend(c, sim)))
print("hidden:      ", genre(records[purchases[1][-1]]))
