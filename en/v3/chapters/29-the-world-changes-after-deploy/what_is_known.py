import pandas as pd

from in_production import model, scores, applications

p = applications()
p["score"] = scores(model(), p)
today = pd.Timestamp("2027-06-14")
p["due"] = (today - p["origination_date"]).dt.days // 30
p["past_due"] = p["current_days_past_due"] > 0
p["reached_30"] = p["past_due_30_date"].notna()
fest = p["business_type"] == "festival vendor"
p["group"] = fest.map({True: "vendor", False: "others"})
month = p["origination_date"].dt.month.rename("month")

summary = p.groupby([month, "group"]).agg(
    apps=("score", "size"), due=("due", "median"),
    predicted=("score", "mean"), late=("past_due", "mean"),
    at_30=("reached_30", "mean"))
print(summary.round(3).to_string())
