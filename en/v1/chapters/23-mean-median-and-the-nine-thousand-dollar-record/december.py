from generate_counter import month_sales
from summary import std_dev, mean, median, percentile

november = month_sales(1111, 112)
december = month_sales(1225, 115) + [9000.00]  # and the rarity

print("                  mean  median   stddev      p90")
for name, v in [("november", november), ("december", december),
                ("dec. without rare", december[:-1])]:
    print(f"{name:17s} {mean(v):8.2f} {median(v):8.2f}"
          f" {std_dev(v):8.2f} {percentile(v, 90):8.2f}")
jump = mean(december) / mean(november) - 1
print(f"average-ticket jump: {jump:.0%}")
