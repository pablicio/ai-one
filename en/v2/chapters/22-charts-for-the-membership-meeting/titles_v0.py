import matplotlib.pyplot as plt

fig, (left, right) = plt.subplots(1, 2)
left.bar(["2026", "2027"], [686.4, 707.2])
plt.title("axis from 680")
right.bar(["2026", "2027"], [686.4, 707.2])
plt.title("axis from zero")
print([ax.get_title() for ax in fig.axes])
