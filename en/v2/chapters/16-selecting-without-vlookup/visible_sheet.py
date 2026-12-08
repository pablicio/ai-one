import pandas as pd

spreadsheet = "data/raw/TRUEUP_FINAL_v7_THIS_TIME.xlsx"
visible = pd.read_excel(spreadsheet, sheet_name="True-up")
print(visible["kWh"].dtype)
print(visible["kWh"].notna().sum(), "cells with a number")
