p = 0.004
sens = 0.95
false_alarm = 0.02
while sens * p / (sens * p + false_alarm * (1 - p)) < 0.5:
    false_alarm = false_alarm * 0.99
print(f"false alarm needed: {false_alarm:.5f}")
new = sens * p / (sens * p + 0.005 * (1 - p))
print(f"at 0.5%: {new:.3f}")
