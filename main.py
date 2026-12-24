import asyncio
import json
import ssl
import websockets
import certifi

async def main():
    #What i wanna get from the kraken websocket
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

    #make security certificate to connect to kraken websocket
    ssl_context = ssl.create_default_context(cafile=certifi.where())
    uri = "wss://ws.kraken.com/v2"

    #Actually connect to kraken websocket
    async with websockets.connect(uri=uri, ssl=ssl_context) as websocket:
        #send my request to the websocket to get my info
        await websocket.send(json.dumps(msg))
        information = []
        for __ in range(20):
            #Get the data from the websocket with .recv() and get it as json data and save it to an array
            data = await websocket.recv()
            information.append(data)

        #Create/open data.json and write to it and put all my data there
        with open("data.json", "w", encoding="utf-8") as file:
            json.dump(information, file, indent=4)

#Run the actual code
asyncio.run(main())
