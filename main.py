import requests, os, json, datetime
COINS = ["SOLUSDT", "XRPUSDT", "BTCUSDT"]
def get_price(s):
    try:
        r = requests.get(f"https://api.binance.com/api/v3/ticker/price?symbol={s}", timeout=10)
        return float(r.json()["price"])
    except: return None

history = []
if os.path.exists("history.json"):
    try: history = json.load(open("history.json"))
    except: history = []

now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
for coin in COINS:
    price = get_price(coin)
    if price:
        if coin=="SOLUSDT": sig = "LONG" if price>100 else "WAIT"
        elif coin=="XRPUSDT": sig = "LONG" if price>2 else "WAIT"
        else: sig = "INFO"
        history.append({"time": now, "coin": coin, "price": price, "signal": sig, "result": "OPEN"})

history = history[-100:]
json.dump(history, open("history.json","w"), indent=2)

rows = ""
for h in reversed(history):
    rows += f"<tr><td>{h['time']}</td><td>{h['coin']}</td><td>${h['price']}</td><td>{h['signal']}</td><td>{h['result']}</td></tr>"

open("index.html","w").write(f"""<html><head><title>V9 Signals</title><style>body{{font-family:Arial;padding:20px}}table{{width:100%;border-collapse:collapse}}td,th{{border:1px solid #ccc;padding:8px}}</style></head><body><h1>V9 PRO - SOL PRIORITY - LIVE RECORD</h1><p>Last Update: {now}</p><table><tr><th>Time</th><th>Coin</th><th>Price</th><th>Signal</th><th>Win/Lose</th></tr>{rows}</table></body></html>""")
print("V9 DONE - Website Updated")
