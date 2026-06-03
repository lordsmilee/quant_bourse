import pandas as pd
from config import MA_WINDOW

def run_strategy(df,ma_window) : 
    df["ma"] = df["price"].rolling(ma_window).mean()
    df["signal"] = df["price"] > df["ma"]
    df["buy"] = (
        (df["signal"]==True) & (df["signal"].shift(1)==False)
    )
    df["sell"] = (
        (df["signal"]==True) & df["signal"].shift(1) ==True
    )
    df["position"] = df["signal"].shift(1).fillna(0).astype(int)
    df["returns"] = df["price"].pct_change().fillna(0)
    df["strategy_returns"] = (df["position"] * df["returns"]).fillna(0)
    df["equity"] = (1+df["strategy_returns"]).cumprod()*100
    print("\n BUY SIGNALS :")
    print(df[df["buy"]][["price"]])
    print("\n sell signals:")
    print(df[df["sell"]][["price"]])
    return df