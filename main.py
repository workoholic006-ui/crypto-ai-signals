
import json
import urllib.request

url = "https://contract.mexc.com/api/v1/contract/ticker?symbol=BTC_USDT"

request = urllib.request.Request(
    url,
    headers={"User-Agent": "Mozilla/5.0"}
)

with urllib.request.urlopen(request, timeout=20) as response:
    result = json.loads(response.read().decode())

if result.get("success"):
    data = result["data"]
    print("MEXC connection successful!")
    print("BTCUSDT live price:", data["lastPrice"])
else:
    print("MEXC returned an error:", result)
