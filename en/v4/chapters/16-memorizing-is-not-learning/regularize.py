import numpy as np

from numpy_mlp.augment import shift
from numpy_mlp.layers import Net
from numpy_mlp.data import mnist_vectors
from numpy_mlp.optimizers import Adam
from numpy_mlp.train import evaluate, one_epoch

(X, y), (Xv, yv), _ = mnist_vectors()
X, y = X[:5_000], y[:5_000]                 # only five thousand
EPOCHS = 40


def train(decay=0.0, dropout=0.0, augments=False):
    net = Net([784, 300, 300, 10], dropout=dropout)
    optimizer = Adam(net, decay=decay)
    rng = np.random.default_rng(0)
    shifter = np.random.default_rng(1)
    augment = None
    if augments:
        def augment(batch):
            return shift(batch, shifter)
    best = (np.inf, 0, 0.0)          # loss, epoch, accuracy
    for epoch in range(1, EPOCHS + 1):
        net.mode(training=True)
        one_epoch(net, optimizer, X, y, 64, rng, augment)
        net.mode(training=False)
        loss_v, acc_v = evaluate(net, Xv, yv)
        best = min(best, (loss_v, epoch, acc_v))
    return evaluate(net, X, y)[1], acc_v, best


three = {"decay": 1e-3, "dropout": 0.5, "augments": True}
recipes = {"nothing": {},
           "decay 1e-3": {"decay": 1e-3},
           "dropout 0.5": {"dropout": 0.5},
           "shifts": {"augments": True},
           "the three together": three}
print("technique        train   validation   stopping at the best")
for name, kw in recipes.items():
    train_acc, valid, (_, epoch, acc) = train(**kw)
    print(f"{name:18} {train_acc:7.2%} {valid:10.2%}"
          f"   epoch {epoch:2}: {acc:.2%}")
