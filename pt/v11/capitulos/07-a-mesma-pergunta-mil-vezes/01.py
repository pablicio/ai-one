from collections import Counter
servidas = Counter(s for _, (s, _) in exemplos)
print(servidas.most_common(5))
