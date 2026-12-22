import asyncio
import json
import ssl
import websockets
import certifi

async def main():
    msg = {
        "method": "subscribe",
        "params": {
            "channel": "book",
            "symbol": [
                "BTC/USD"
            ],
            "depth": 10
        }
    }
    ssl_context = ssl.create_default_context(cafile=certifi.where())
    uri = "wss://ws.kraken.com/v2"

    async with websockets.connect(uri=uri, ssl=ssl_context) as websocket:
        await websocket.send(json.dumps(msg))
        information = []
        for __ in range(20):
            data = await websocket.recv()
            data = json.loads(data)
            information.append(data)

        with open("data.json", "w", encoding="utf-8") as file:
            json.dump(information, file, indent=4)

asyncio.run(main())
