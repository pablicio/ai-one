import matplotlib.pyplot as plt
import torch

from leaf.dataset import split, table
from leaf.borrowed import train_head

matrices = torch.load("features.pt")
xt, yt = matrices["train"]
xv, yv = matrices["validation"]

# actions: 0 do not treat, 1 against rust, 2 Cercospora,
# 3 leaf miner, 4 phoma; healthy and sunscald ask for action 0
ACTION = torch.tensor([0, 1, 2, 3, 4, 0])
APPLY = torch.tensor([0, 380, 380, 380, 380.0])    # $/ha
LOSS = torch.tensor([0, 2000, 1200, 900, 1200, 0.0])
wrong = ACTION[:, None] != torch.arange(5)[None, :]
cost = APPLY[None, :] + LOSS[:, None] * wrong      # 6 × 5
C = cost - cost.min(dim=1, keepdim=True).values    # the lost
print("cost of each error ($/ha), class × action:")
print(C.int())


def out_of_fold():
    """Training probabilities, each farm judged by a
    head that did not see it (as in chapter 18)."""
    rows = [f for f in table()
            if split(f["farm"]) == "train"]
    farms = sorted({f["farm"] for f in rows})
    fold = torch.tensor([farms.index(f["farm"]) % 5
                         for f in rows])
    P = torch.zeros(len(yt), 6)
    for k in range(5):
        head = train_head(xt[fold != k], yt[fold != k])
        with torch.no_grad():
            P[fold == k] = head(xt[fold == k]).softmax(1)
    return P


def highest(P):
    return ACTION[P.argmax(dim=1)]


def risk(P):
    return (P @ C).argmin(dim=1)        # N × 6 · 6 × 5


def threshold(t):
    def rule(P):
        action = highest(P)
        action[P[:, 1] >= t] = 1        # rust from t on
        return action
    return rule


def balance(P, y, rule):
    action = rule(P)
    missed = ((y == 1) & (action != 1)).sum()
    extra = ((y != 1) & (action == 1)).sum()
    return C[y, action].sum().item(), missed, extra


Pt = out_of_fold()
head = train_head(xt, yt)
with torch.no_grad():
    Pv = head(xv).softmax(dim=1)
RULES = [("highest prob.", highest), ("min. risk", risk),
         ("threshold 0.2", threshold(0.2))]
for split_name, P, y in [("train, out of fold", Pt, yt),
                         ("validation", Pv, yv)]:
    print(f"\n{split_name}")
    print("  rule             cost  rust missed  extra")
    for name, rule in RULES:
        total_cost, missed, extra = balance(P, y, rule)
        print(f"  {name:13} {total_cost:7,.0f} {missed:13}"
              f" {extra:7}")

thresholds = [i / 100 for i in range(2, 100, 2)]
costs = [balance(Pt, yt, threshold(t))[0] for t in thresholds]
fig, ax = plt.subplots(figsize=(6, 3.2))
ax.plot(thresholds, costs)
ax.axhline(balance(Pt, yt, highest)[0], color="gray", ls="--",
           label="highest probability")
ax.set_xlabel("probability threshold for treating rust")
ax.set_ylabel("cost on training ($)")
ax.legend()
fig.tight_layout()
fig.savefig("threshold.png", dpi=300)
