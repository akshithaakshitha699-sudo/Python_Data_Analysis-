
import pandas as pd

def analyze_data():
    df = pd.read_csv("dataset.csv")

    print("\nSTUDENT PERFORMANCE ANALYSIS")
    print(df)

    print("\nAverage Marks:")
    print(df[["Python", "Java", "DBMS"]].mean())

    print("\nHighest Total Marks:")
    print(df.loc[df["Total"].idxmax()])

    return df
