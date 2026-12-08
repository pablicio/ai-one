from recent import recent
from risk.champion import FINAL_COLUMNS, trained
from risk.data import seal, table
from risk.explain import what_if
from risk.purpose import with_debt

model = trained()
unlocked, _ = seal(with_debt(table()))
r = with_debt(recent())
phone = r["reference_phone"]
account = r[phone == "(71) 98877-1203"].head(1)
risk, effects = what_if(model, account, unlocked, FINAL_COLUMNS)
print(f"one of the nine accounts: {risk:.1%}")
print((100 * effects["change"]).round(1).to_string())
