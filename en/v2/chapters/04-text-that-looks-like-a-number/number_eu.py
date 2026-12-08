# three lines from manufacturer A's February file
line1 = "01/02/2027;11:00;INV-01;1.652,9"
line2 = "08/02/2027;12:00;INV-10;936,0"
line3 = "10/02/2027;12:00;INV-10;1,0473"

text1 = line1.split(";")[3]
text2 = line2.split(";")[3]
text3 = line3.split(";")[3]

value1 = float(text1.replace(".", "").replace(",", "."))
value2 = float(text2.replace(".", "").replace(",", "."))
value3 = float(text3.replace(".", "").replace(",", "."))

swap = str.maketrans(",.", ".,")
print(f"{text1!r:>10} -> {value1:9.4f} -> "
      f"{f'{value1:,.1f}'.translate(swap)}")
print(f"{text2!r:>10} -> {value2:9.4f} -> "
      f"{f'{value2:,.1f}'.translate(swap)}")
print(f"{text3!r:>10} -> {value3:9.4f} -> "
      f"{f'{value3:,.1f}'.translate(swap)}")
