import pandas as pd
import numpy as np

def load_data(path):
    df = pd.read_csv(path)
    df.drop_duplicates(inplace=True)
    df.fillna(df.mean(numeric_only=True), inplace=True)
    df["Average"] = df[["Math","Science","English"]].mean(axis=1)
    return df

def department_average(df):
    return df.groupby("Department")[["Math","Science","English","Average"]].mean()

def numpy_stats(df):
    arr = df[["Math","Science","English"]].to_numpy()
    return {
        "mean": np.mean(arr),
        "max": np.max(arr),
        "min": np.min(arr),
        "std": np.std(arr)
    }
