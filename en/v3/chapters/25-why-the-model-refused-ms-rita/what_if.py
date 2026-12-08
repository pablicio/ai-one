from ms_cida_application import ms_cida_application
from risk.champion import FINAL_COLUMNS, trained
from risk.data import seal, table
from risk.explain import what_if
from risk.purpose import with_debt


def show(v):
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return str(v)
    return f"{v:,.2f}".rstrip("0").rstrip(".")


model = trained()
unlocked, _ = seal(with_debt(table()))
risk, effects = what_if(model, ms_cida_application(), unlocked,
                        FINAL_COLUMNS)
print(f"Ms. Cida, the champion: {risk:.1%}\n")
effects["change"] = 100 * effects["change"]
print(effects.map(show).to_string())
