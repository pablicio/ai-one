def neuron(inputs, weights, threshold):
    """The 1943 neuron: fires if the sum gets there."""
    total = sum(e * p for e, p in zip(inputs, weights))
    return 1 if total >= threshold else 0


print(" a  b  AND  OR")
for a in (0, 1):
    for b in (0, 1):
        both = neuron((a, b), (1, 1), threshold=2)
        either = neuron((a, b), (1, 1), threshold=1)
        print(f" {a}  {b}   {both}   {either}")
print("NOT 0 =", neuron((0,), (-1,), threshold=0),
      " NOT 1 =", neuron((1,), (-1,), threshold=0))
