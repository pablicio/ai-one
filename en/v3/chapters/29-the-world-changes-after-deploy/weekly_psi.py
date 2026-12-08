from in_production import model, scores, applications, reference
from risk.monitor import status, psi

m = model()
ref = scores(m, reference())
p = applications()
p["score"] = scores(m, p)
week = p["origination_date"].dt.to_period("W").dt.start_time

print("week  apps  vendors  mean risk  PSI  status")
for start, g in p.groupby(week):
    fest = (g["business_type"] == "festival vendor").mean()
    value = psi(ref, g["score"])
    mean = g["score"].mean()
    print(f"{start:%m/%d} {len(g):7} {fest:10.0%}"
          f" {mean:11.1%} {value:5.2f}  {status(value)}")
