import pandas as pd


def digits(series):
    return series.str.replace(r"\D", "", regex=True)


submission = pd.read_csv("data/raw/submissions/trueup_2027-02.csv",
                         sep=";", decimal=",", thousands=".",
                         dtype={"Member ID": "string"})
ged = pd.read_csv("data/raw/ged/compensation/"
                  "compensation_2027-02.csv", sep=";",
                  encoding="latin-1", decimal=",",
                  thousands=".", dtype={"Member ID": "string"})

applied = ged.set_index(digits(ged["Member ID"]))["Amount ($)"]
sent = digits(submission["Member ID"])
submission["applied"] = sent.str.zfill(11).map(applied)
short = submission[sent.str.len() != 11]

if __name__ == "__main__":
    print(len(short), "member IDs sent with fewer than 11 digits")
    print(short.sort_values("Amount", ascending=False)
          [["Member ID", "Name", "Amount", "applied"]].head(3))
    sent_d, applied_d = short[["Amount", "applied"]].sum()
    print(f"sent to them:    $ {sent_d:9,.2f}")
    print(f"applied to them: $ {applied_d:9,.2f}")
