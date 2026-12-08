from ms_cida_application import ms_cida_application
from first_model import FINANCIAL, first_model
from risk.champion import FINAL_COLUMNS, trained
from risk.data import with_features, table, train_valid

train, _ = train_valid(table())
first = first_model(train)
champion = trained()
cida = ms_cida_application()

print("revenue    late  first model  champion")
for rev, late in [(1830, 1), (2500, 1), (3000, 1),
                  (4200, 1), (4200, 0)]:
    other = cida.copy()
    other["declared_revenue"] = rev
    other["previous_delinquencies"] = late
    other = with_features(other)    # remakes the burden
    p1 = first.predict_proba(other[FINANCIAL])[0, 1]
    p2 = champion.predict_proba(other[FINAL_COLUMNS])[0, 1]
    print(f"{rev:11,} {late:5} {p1:12.1%} {p2:8.1%}")
