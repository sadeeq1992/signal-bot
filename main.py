import time, requests, os

BOT_TOKEN = os.getenv("BOT_TOKEN", "123456")
CHAT_ID = os.getenv("CHAT_ID", "0")

# V9 - SOL PRIORITY
COINS = ["SOLUSDT", "XRPUSDT", "BTCUSDT"]

def get_price(symbol):
    try:
        r = requests.get(f"https://api.binance.com/api/v3/ticker/price?symbol={symbol}", timeout=10)
        return float(r.json()["price"])
    except:
        return None

def send(msg):
    print(msg)
    if BOT_TOKEN == "123456":
        return
    try:
        requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        json={"chat_id": CHAT_ID, "text": msg})
    except:
        pass

print("V9 PRO BOT STARTED - SOL PRIORITY")

while True:
    for coin in COINS:
        price = get_price(coin)
        if price:
            # Simple V9 Logic - SOL ko zyada weight
            if coin == "SOLUSDT":
                signal = "🟢 SOL STRONG - LONG" if price > 100 else "🔴 SOL WEAK - WAIT"
            elif coin == "XRPUSDT":
                signal = "🟢 XRP LONG" if price > 2 else "🔴 XRP WAIT"
            else:
                signal = f"BTC Price: {price}"
            
            msg = f"V9 SIGNAL\n{coin}: ${price}\n{signal}"
            send(msg)
            print(msg)
    print("Waiting 5 min...")
    time.sleep(300)
