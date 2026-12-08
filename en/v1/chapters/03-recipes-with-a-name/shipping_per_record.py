import matplotlib.pyplot as plt

from shipping import shipping, package_weight

records = list(range(1, 21))
per_record = []
for n in records:
    per_record.append(shipping(package_weight(n)) / n)

plt.figure(figsize=(6, 3.5))
plt.plot(records, per_record, marker="o", linestyle="none")
plt.xlabel("records in the package")
plt.ylabel("shipping per record ($)")
plt.savefig("frete_por_disco.png", dpi=300,
            bbox_inches="tight")
for n in [7, 8, 12, 13]:
    print(n, round(per_record[n - 1], 2))
