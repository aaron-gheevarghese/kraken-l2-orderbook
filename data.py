from decimal import Decimal
import json
from orderbook import OrderBook

def main():
    #Read from data.json
    with open("data.json", "r", encoding="utf-8") as file:
            content = file.read()

    #This is important, content comes data.json as one big ass string, i turn that into a list of strings with this
    content = json.loads(content)
    data = []
    #I got my list of strings now all i need to do is turn it to json and im done, decmial conversion to make sure numbers are consistent with kraken's.
    for __ in content:
          data.append(json.loads(__, parse_float=Decimal))

    #data confusing as fuck so i just go through and find the snapshot part which is the part i care about, break bc nothing else in it matters.
    information = {}
    for row in data:
          if "type" in row:
                if row["type"] == "snapshot":
                    information = row
                    break

    updates = []
    for row in data:
          if "type" in row:
                if row["channel"] == "book" and row["type"] == "update":
                      updates.append(row)
            
    #now i got my snapshot just gotta find the bids and asks which i do explicitly in this loop
    bidsAndAsks = information["data"]
    bids, asks = [], []
    for data in bidsAndAsks:
          for row in data:
                if row == "bids":
                      bids = data[row]
                elif row == "asks":
                      asks = data[row]
                      break

    orderBook = OrderBook(bids, asks)
    orderBook.update(updates)

    for bid in orderBook.bids:
         print("This is a bid: ", bid)
    print("Length of new bids list: ", len(orderBook.bids))
    
    for ask in orderBook.asks:
        print("This is a ask: ", ask)
    print("Length of new asks list: ", len(orderBook.asks))
    
    print("All Done")

#run code
main()