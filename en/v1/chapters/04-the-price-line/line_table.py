from line import fair_price

for grade in range(1, 11):
    print(f"grade {grade:2d}  ${fair_price(grade):7.2f}")
