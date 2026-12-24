from decimal import Decimal
import json

def main():
    BIDS, ASKS = [], []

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

    #bids gotta be sorted highest to lowest, asks gotta be sorted lowest to highest which is done by default. now i use that lambda to make sure everything is sorted by price.
    bids = sorted(bids, key=lambda x: x["price"], reverse=True)
    asks = sorted(asks, key=lambda x: x["price"])

    for update in updates:
        for element in update["data"][0]["bids"]:
            updateBid = element["price"]
            if updateBid < bids[-1]["price"] and element["qty"] > 0:
                bids.append(element)
            else:
                left, right = 0, len(bids) - 1
                while left <= right:
                    mid = (left + right) // 2
                    if updateBid == bids[mid]["price"] and element["qty"]:
                        bids[mid]["qty"] = element["qty"]
                        break
                    elif updateBid == bids[mid]["price"] and element["qty"] == 0:
                        bids.remove(bids[mid])
                        break
                    elif updateBid < bids[mid]["price"]:
                        left = mid + 1
                    else:
                            right = mid - 1

            if element not in bids and element["qty"]:
                bids.insert(left, element)

        for element in update["data"][0]["asks"]:
            updateAsk = element["price"]
            if updateAsk > asks[-1]["price"] and element["qty"] > 0:
                asks.append(element)
            else:
                left, right = 0, len(asks) - 1
                while left <= right:
                    mid = (left + right) // 2
                    if updateAsk == asks[mid]["price"] and element["qty"]:
                        asks[mid]["qty"] = element["qty"]
                        break
                    elif updateAsk == asks[mid]["price"] and element["qty"] == 0:
                        asks.remove(asks[mid])
                        break
                    elif updateAsk > asks[mid]["price"]:
                        left = mid + 1
                    else:
                            right = mid - 1

            if element not in asks and element["qty"]:
                asks.insert(left, element)

    bids = bids[:10]
    asks = asks[:10]
    
    for bid in bids:
         print("This is a bid: ", bid)
    print("Length of new bids list: ", len(bids))
    
    for ask in asks:
        print("This is a ask: ", ask)
    
    print("Length of new asks list: ", len(asks))
    
    print("All Done")

#run code
main()