import pandas as pd

def get_data():
    df = pd.read_csv("data/prices.csv")
    return df    