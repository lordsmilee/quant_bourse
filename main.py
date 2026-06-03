import pandas as pd

""""
import requests
try :
    url = "https://www.tsetmc.com/tsev2/data/search.aspx?skey=فولاد"
    headers = {
            "User-Agent" : "Mozilla/5.0"
              }
    r = requests.get(url, headers=headers)
    
    print(r.text)

except Exception as e:
    print("error:",e)


"""""
"""""
import requests
from bs4 import BeautifulSoup

url = "http://www.tsetmc.com/"

r = requests.get(url)
soup = BeautifulSoup(r.text,"html.parser")
links = soup.find_all("a")
print(len(links))
"""
"""""
import requests
url = "http://cdn.tesetmc.com/api/ClosingPrice/GetClosingPriceDailyList/46348559193224090/0"
r = requests.get(url)

print(r.status_code)
print(r.text[:300])
"""
"""""
from requests_html import HTMLSession
session = HTMLSession()
url = "http://www.tsetmc.com/"
r = session.get(url)
print(r.html.html[:300])
"""
"""""
import requests
url = "https://old.tsetmc.com/tsev2/data/MarketWatchPlus/.aspx"
r = requests.get(url,headers={"user-Agent":"Mozilla/5.0"})
print(len(r.text))
print(r.text[:300])
"""
""""
import requests

url = "https://www.tsetmc.com/tsev2/data/MarketWatchPlus/.aspx"
r = requests.get(url,headers={"User-Agent":"Mozilla/5.0"})
print(r.text[:500])
"""
"""
import pandas as pd
prices = [100,102,101,105,107,106,108,110,108,112]
df = pd.DataFrame({"price": prices })
df["ma"] = df["price"].rolling(3).mean()
df["signal"] = df["price"] > df["ma"]
df["position"] = df["signal"].shift(1).fillna(0).astype(int)
df["returns"] = df["price"].pct_change().fillna(0)
df["strategy_returns"] = df["position"]*df["returns"]
df["equity"] = (1+df["strategy_returns"]).cumprod()
print(df)
signals = df[df["signal"]!= df["signal"].shift(1)]
print("\nSIGNALS:")
print(df[df["signal"] != df["signal"].shift(1)][["price","signal"]])
print("\nFinal Equity :",df["equity"].iloc[-1])
#print(signals[["price","signal"]])
"""
from strategies.ma_strategy import run_strategy
from data.data_loader import get_data
from config import MA_WINDOW

df_data = get_data()
"""
df = run_strategy(prices)
print(df)
print("\nFinal Equity:",df["equity"].iloc[-1])
"""
best_equity = 0
best_window = None
for window in MA_WINDOW:
    df = run_strategy(df_data.copy(),window)
    equity = df["equity"].iloc[-1]
    print(f"MA {window} --> Equity: {equity}")
    if equity > best_equity :
        best_equity = equity
        best_window = window


"""
    print(f"\n==== MA {window}=====")
    df = run_strategy(prices,window)
    print("Final Equity:",df["equity"].iloc[-1])
"""

results = {
    "best_ma" : best_window,
    "best_equity" :best_equity
}

results_df = pd.DataFrame([results])
results_df.to_csv("results.csv",index=False)
print("\n results.csv saved")
print("\nBEST RESULT")
print(results)
