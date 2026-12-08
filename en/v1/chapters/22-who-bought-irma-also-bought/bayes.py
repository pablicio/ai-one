import random

p_fraud = 0.004        # base rate: 4 in a thousand orders
sensitivity = 0.95    # P(alert | fraud), from slide 31
false_alarm = 0.02     # P(alert | honest), from slide 31

p_alert = (sensitivity * p_fraud
            + false_alarm * (1 - p_fraud))
p_fraud_given_alert = sensitivity * p_fraud / p_alert
print(f"P(alert)          = {p_alert:.5f}")
print(f"P(fraud | alert) = {p_fraud_given_alert:.4f}")

random.seed(12)
alerts = 0
frauds_alerted = 0
for _ in range(200_000):
    fraud = random.random() < p_fraud
    chance = sensitivity if fraud else false_alarm
    if random.random() < chance:
        alerts += 1
        if fraud:
            frauds_alerted += 1
print(f"simulation: {alerts} alerts, "
      f"{frauds_alerted} frauds, "
      f"{frauds_alerted / alerts:.4f}")
