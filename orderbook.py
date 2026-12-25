class OrderBook:
    def __init__(self, bids, asks):
        #bids gotta be sorted highest to lowest, asks gotta be sorted lowest to highest which is done by default. now i use that lambda to make sure everything is sorted by price.
        self.bids = sorted(bids, key=lambda x: x["price"], reverse=True)
        self.asks = sorted(asks, key=lambda x: x["price"])
        self.bids = self.bids[:10]
        self.asks = self.asks[:10]
        self.best_bid = self.bids[0]["price"]
        self.best_ask = self.asks[0]["price"]
        self.spread = self.best_ask - self.best_bid

    def update(self, updates):
        for update in updates:
                for element in update["data"][0]["bids"]:
                    updateBid = element["price"]
                    if updateBid < self.bids[-1]["price"] and element["qty"] > 0:
                        self.bids.append(element)
                    else:
                        left, right = 0, len(self.bids) - 1
                        while left <= right:
                            mid = (left + right) // 2
                            if updateBid == self.bids[mid]["price"] and element["qty"]:
                                self.bids[mid]["qty"] = element["qty"]
                                break
                            elif updateBid == self.bids[mid]["price"] and element["qty"] == 0:
                                self.bids.remove(self.bids[mid])
                                break
                            elif updateBid < self.bids[mid]["price"]:
                                left = mid + 1
                            else:
                                    right = mid - 1
        
                    if element not in self.bids and element["qty"]:
                        self.bids.insert(left, element)
        
                for element in update["data"][0]["asks"]:
                    updateAsk = element["price"]
                    if updateAsk > self.asks[-1]["price"] and element["qty"] > 0:
                        self.asks.append(element)
                    else:
                        left, right = 0, len(self.asks) - 1
                        while left <= right:
                            mid = (left + right) // 2
                            if updateAsk == self.asks[mid]["price"] and element["qty"]:
                                self.asks[mid]["qty"] = element["qty"]
                                break
                            elif updateAsk == self.asks[mid]["price"] and element["qty"] == 0:
                                self.asks.remove(self.asks[mid])
                                break
                            elif updateAsk > self.asks[mid]["price"]:
                                left = mid + 1
                            else:
                                    right = mid - 1
        
                    if element not in self.asks and element["qty"]:
                        self.asks.insert(left, element)

        self.bids = self.bids[:10]
        self.asks = self.asks[:10]
        self.best_bid = self.bids[0]["price"]
        self.best_ask = self.asks[0]["price"]
        self.spread = self.best_ask - self.best_bid


