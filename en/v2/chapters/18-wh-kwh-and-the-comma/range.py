from trueup.reading import read_espanola

a = read_espanola("2027-02")
maximum = a.groupby("Date")["Energy"].max()
print(maximum.loc["06/02/2027":"13/02/2027"])
suspects = maximum[maximum < 10]
print("suspect days:", list(suspects.index))
