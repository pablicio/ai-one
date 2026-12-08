from openpyxl import load_workbook

file = "data/raw/TRUEUP_FINAL_v7_THIS_TIME.xlsx"
workbook = load_workbook(file)
print(workbook.sheetnames)
print(workbook["DO NOT DELETE"].sheet_state)

visible = workbook["True-up"].iter_rows(min_row=2,
                                        values_only=True)
hidden = workbook["DO NOT DELETE"].iter_rows(min_row=2,
                                             values_only=True)
different = 0
for n, (v, h) in enumerate(zip(visible, hidden), start=2):
    if v[4] != h[4]:
        different += 1
        if different <= 2:
            print(n, v[1], "| in front:", v[4])
            print("   in back:", h[4])
print(different, "different rows")
