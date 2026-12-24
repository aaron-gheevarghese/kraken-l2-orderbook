from decimal import Decimal
import json

def main():
    with open("data.json", "r", encoding="utf-8") as file:
            content = file.read()

    content = json.loads(content)
    data = []
    for __ in content:
          data.append(json.loads(__, parse_float=Decimal))

    information = {}
    for row in data:
          if "type" in row:
                if row["type"] == "snapshot":
                    information = row
                    break

    information = information["data"]
    bids, asks = [], []
    for data in information:
          for row in data:
                if row == "bids":
                      bids = data[row]
                elif row == "asks":
                      asks = data[row]
                      break

    bids = sorted(bids, key=lambda x: x["price"], reverse=True)
    asks = sorted(asks, key=lambda x: x["price"])
    bestBid, bestAsk, spread  = bids[0]["price"], asks[0]["price"], asks[0]["price"] - bids[0]["price"]
    print("Best Bid: ", bestBid)
    print("Best Ask: ", bestAsk)
    print("Spread: ", spread)
    print("All Done")

main()