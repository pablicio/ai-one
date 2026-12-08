import torch

from leaf.dataset import CLASSES, split, table
from leaf.siamese import Projection, triplet_loss

xt, label = torch.load("features.pt")["train"]
truth = torch.tensor([CLASSES.index(f["truth"])
                      for f in table()
                      if split(f["farm"]) == "train"])
for name, yt in (("Dr. Edson's labels", label),
                 ("what was drawn", truth)):
    torch.manual_seed(0)
    projection = Projection()
    params = projection.parameters()
    optimizer = torch.optim.Adam(params, lr=1e-3)
    rng = torch.Generator().manual_seed(1)
    for step in range(1, 1001):
        # balanced batch: 20 photos of each of the 6 classes
        batch = torch.cat([
            (yt == c).nonzero().flatten()[
                torch.randint((yt == c).sum(), (20,),
                              generator=rng)]
            for c in range(6)])
        optimizer.zero_grad()
        p = triplet_loss(projection(xt[batch]), yt[batch])
        p.backward()
        optimizer.step()
    print(f"{name:21} triplet loss at the end {p.item():.3f}")
    if yt is label:                    # the one the project would have
        torch.save(projection.state_dict(), "projection.pt")
