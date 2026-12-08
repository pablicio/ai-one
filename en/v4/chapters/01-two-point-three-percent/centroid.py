from collections import Counter

import numpy as np

from mnist import load

X, y = load("train")
Xt, yt = load("test")
# a vector of 784 numbers from 0 to 1 per image
X = X.reshape(len(X), 784) / 255
Xt = Xt.reshape(len(Xt), 784) / 255

# the "average digit" of each class
centers = np.stack([X[y == d].mean(axis=0) for d in range(10)])
diff = Xt[:, None, :] - centers[None, :, :]
dist = (diff**2).sum(axis=2)
predicted = dist.argmin(axis=1)

print(f"test accuracy: {(predicted == yt).mean():.1%}")
errors = Counter(zip(yt[predicted != yt].tolist(),
                     predicted[predicted != yt].tolist()))
print("the most common confusions (was, read as, how many):")
for (was, read), n in errors.most_common(5):
    print(f"  {was} read as {read}: {n}")
