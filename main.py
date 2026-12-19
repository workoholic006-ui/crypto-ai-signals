import json
import urllib.request

url = "https://contract.mexc.com/api/v1/contract/kline/BTC_USDT?interval=Min60"
request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})

with urllib.request.urlopen(request, timeout=20) as response:
    result = json.loads(response.read().decode())

if result.get("success"):
    print("MEXC connection successful!")
    print("Latest BTCUSDT price:", result["data"]["close"][-1])
else:
    print("MEXC returned an error:", result)
