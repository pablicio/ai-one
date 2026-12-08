"""After origination: pay on time, go late or stop."""
from datetime import timedelta

from world import rng


def outcome(e, p):
    """Draws, by the risk p, how the loan ends."""
    d0, n = e["origination_date"], e["installments"]
    end = {"stops_on": None, "late_on": None,
           "late_days": 0}
    if rng.random() < p:
        # stops paying installment k and never pays again
        k = int(rng.integers(1, min(n, 10) + 1))
        end["stops_on"] = d0 + timedelta(days=30 * k)
    elif rng.random() < 0.10 + 0.8 * p:
        # is late on one installment and then catches up
        j = int(rng.integers(1, n + 1))
        end["late_on"] = d0 + timedelta(days=30 * j)
        end["late_days"] = int(rng.integers(5, 86))
    return end


def status_of(e, f, today):
    """How the collections system sees the loan on `today`."""
    d0, n = e["origination_date"], e["installments"]
    last = d0 + timedelta(days=30 * n)
    s = {"application_id": e["application_id"], "status": "current",
         "current_days_past_due": 0, "past_due_30_date": None,
         "past_due_60_date": None, "past_due_90_date": None,
         "payoff_date": None, "writeoff_date": None}
    stopped = f["stops_on"]
    if stopped is not None and stopped <= today:
        days = (today - stopped).days
        for mark in (30, 60, 90):
            if days >= mark:
                s[f"past_due_{mark}_date"] = (
                    stopped + timedelta(mark))
        s["current_days_past_due"] = days
        s["status"] = "late"
        if days >= 360:
            s["status"] = "written off"
            s["writeoff_date"] = stopped + timedelta(days=360)
        paid = (stopped - d0).days // 30 - 1
    else:
        paid = min(n, max(0, (today - d0).days // 30))
        late_end = None
        start = f["late_on"]
        if start is not None and start <= today:
            late_end = start + timedelta(f["late_days"])
            days = min((today - start).days, f["late_days"])
            for mark in (30, 60):
                if days >= mark:
                    s[f"past_due_{mark}_date"] = (
                        start + timedelta(mark))
            if today < late_end:
                s["current_days_past_due"] = days
                s["status"] = "late"
        payoff = max(last, late_end or last)
        if payoff <= today:
            s["status"] = "paid off"
            s["payoff_date"] = payoff
            paid = n
    s["outstanding_balance"] = round(e["amount"] * (n - paid) / n, 2)
    return s
