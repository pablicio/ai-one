from trueup.readings import month_readings

readings = month_readings("2027-03")
print(readings.dtypes.to_string())
memory = readings.memory_usage(deep=True) / 1e6
print(memory.round(1).to_string())
print(f"total: {memory.sum():.1f} MB")
