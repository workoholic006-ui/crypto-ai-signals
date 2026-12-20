
import json
import threading
import websocket

URL = "wss://contract.mexc.com/edge"

def on_open(ws):
    print("Connected to MEXC Futures!")

    for symbol in ["BTC_USDT", "SOL_USDT"]:
        ws.send(json.dumps({
            "method": "sub.ticker",
            "param": {"symbol": symbol}
        }))
        print("Subscribed:", symbol)

    def send_ping():
        while ws.keep_running:
            try:
                ws.send(json.dumps({"method": "ping"}))
            except Exception:
                break
            threading.Event().wait(15)

    threading.Thread(target=send_ping, daemon=True).start()

    # Close after 60 seconds for testing
    threading.Timer(60, ws.close).start()

def on_message(ws, message):
    try:
        data = json.loads(message)

        if data.get("channel") == "push.ticker":
            ticker = data["data"]
            print(
                ticker["symbol"],
                "Live price:",
                ticker["lastPrice"]
            )

    except Exception as error:
        print("Data error:", error)

def on_error(ws, error):
    print("WebSocket error:", error)

def on_close(ws, code, message):
    print("Connection closed:", code, message)

ws = websocket.WebSocketApp(
    URL,
    on_open=on_open,
    on_message=on_message,
    on_error=on_error,
    on_close=on_close
)

ws.run_forever()
