from customers import read_customers
from matrix import matrix_times_vector, transpose

names, C = read_customers("customers.csv")
styles = ["frevo", "choro", "jazz", "rock", "forro", "mpb"]

per_customer = matrix_times_vector(C, [1, 1, 1, 1, 1, 1])
per_style = matrix_times_vector(transpose(C),
                                [1, 1, 1, 1, 1, 1])
for name, total in zip(names, per_customer):
    print(f"{name:13s} {total:3d} records")
for style, total in zip(styles, per_style):
    print(f"{style:6s} {total:3d} records")
