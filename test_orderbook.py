from orderbook import OrderBook
from decimal import Decimal
import json

def test_best_ask_and_best_bid_and_spread():
    bids = [
    {"price": Decimal("100"), "qty": Decimal("1")},
    {"price": Decimal("99"), "qty": Decimal("2")},
]

    asks = [
        {"price": Decimal("101"), "qty": Decimal("1")},
        {"price": Decimal("102"), "qty": Decimal("3")},
    ]
    orderbook = OrderBook(bids, asks)
    assert orderbook.best_bid == 100
    assert orderbook.best_ask == 101
    assert orderbook.spread == 1

def test_add_a_new_price_for_bids():
    expected_bids = [
    {"price": Decimal("100"), "qty": Decimal("1")},
    {"price": Decimal("99"), "qty": Decimal("5")},
    {"price": Decimal("98"), "qty": Decimal("2")},
    ]

    bids = [
    {"price": Decimal("100"), "qty": Decimal("1")},
    {"price": Decimal("98"), "qty": Decimal("2")},
    ]

    asks = [
        {"price": Decimal("101"), "qty": Decimal("1")},
        {"price": Decimal("102"), "qty": Decimal("3")},
    ]

    update = [{
        "data": [{
            "bids": [{"price": Decimal("99"), "qty": Decimal("5")}],
            "asks": [],
        }]
    }]

    orderbook = OrderBook(bids, asks)
    orderbook.update(update)

    assert orderbook.bids == expected_bids

def test_changed__bids_qty():
    bids = [
    {"price": Decimal("100"), "qty": Decimal("1")},
    {"price": Decimal("98"), "qty": Decimal("2")},
    ]

    asks = [
        {"price": Decimal("101"), "qty": Decimal("1")},
        {"price": Decimal("102"), "qty": Decimal("3")},
    ]

    update = [{
        "data": [{
            "bids": [{"price": Decimal("100"), "qty": Decimal("7")}],
            "asks": [],
        }]
    }]

    expected_bids = [
        {"price": Decimal("100"), "qty": Decimal("7")},
        {"price": Decimal("98"), "qty": Decimal("2")},
    ]

    orderbook = OrderBook(bids, asks)
    orderbook.update(update)
    assert orderbook.bids == expected_bids

def test_changed_bids_qty_because_of_zero():
    bids = [
    {"price": Decimal("100"), "qty": Decimal("1")},
    {"price": Decimal("98"), "qty": Decimal("2")},
    ]

    asks = [
        {"price": Decimal("101"), "qty": Decimal("1")},
        {"price": Decimal("102"), "qty": Decimal("3")},
    ]

    update = [{
        "data": [{
            "bids": [{"price": Decimal("98"), "qty": Decimal("0")}],
            "asks": [],
        }]
    }]

    expected_bids = [
        {"price": Decimal("100"), "qty": Decimal("1")},
    ]

    orderbook = OrderBook(bids, asks)
    orderbook.update(update)
    assert orderbook.bids == expected_bids

def test_verify_truncation():
    bids = [
        {"price": Decimal("100"), "qty": Decimal("1")},
        {"price": Decimal("99"), "qty": Decimal("1")},
        {"price": Decimal("98"), "qty": Decimal("1")},
        {"price": Decimal("97"), "qty": Decimal("1")},
        {"price": Decimal("96"), "qty": Decimal("1")},
        {"price": Decimal("95"), "qty": Decimal("1")},
        {"price": Decimal("94"), "qty": Decimal("1")},
        {"price": Decimal("93"), "qty": Decimal("1")},
        {"price": Decimal("92"), "qty": Decimal("1")},
        {"price": Decimal("91"), "qty": Decimal("1")},
    ]

    asks = [
        {"price": Decimal("101"), "qty": Decimal("1")},
        {"price": Decimal("102"), "qty": Decimal("1")},
    ]

    update = [{
        "data": [{
            "bids": [{"price": Decimal("100.5"), "qty": Decimal("2")}],
            "asks": [],
        }]
    }]

    orderbook = OrderBook(bids, asks)
    orderbook.update(update)
    assert len(orderbook.bids) == 10
    assert orderbook.bids[0]["price"] == Decimal("100.5") and orderbook.bids[0]["qty"] == 2
    assert orderbook.bids[-1]["price"] == Decimal("92")

def test_add_a_new_price_for_asks():
    bids = [
        {"price": Decimal("100"), "qty": Decimal("1")},
        {"price": Decimal("98"), "qty": Decimal("2")},
    ]

    asks = [
        {"price": Decimal("101"), "qty": Decimal("1")},
        {"price": Decimal("103"), "qty": Decimal("3")},
    ]

    update = [{
        "data": [{
            "bids": [],
            "asks": [{"price": Decimal("102"), "qty": Decimal("4")}],
        }]
    }]

    expected_asks = [
        {"price": Decimal("101"), "qty": Decimal("1")},
        {"price": Decimal("102"), "qty": Decimal("4")},
        {"price": Decimal("103"), "qty": Decimal("3")},
    ]

    orderbook = OrderBook(bids, asks)
    orderbook.update(update)
    assert orderbook.asks == expected_asks

def test_changed_asks_qty_because_of_zero():
    bids = [
        {"price": Decimal("100"), "qty": Decimal("1")},
        {"price": Decimal("98"), "qty": Decimal("2")},
    ]

    expected_bids = [
            {"price": Decimal("100"), "qty": Decimal("1")},
            {"price": Decimal("98"), "qty": Decimal("2")},
        ]

    asks = [
        {"price": Decimal("101"), "qty": Decimal("1")},
        {"price": Decimal("102"), "qty": Decimal("3")},
    ]

    update = [{
        "data": [{
            "bids": [],
            "asks": [{"price": Decimal("101"), "qty": Decimal("0")}],
        }]
    }]

    expected_asks = [
        {"price": Decimal("102"), "qty": Decimal("3")},
    ]

    orderbook = OrderBook(bids, asks)
    orderbook.update(update)
    assert orderbook.asks == expected_asks
    assert orderbook.bids == expected_bids

def test_qty_zero_for_price_not_in_book():
    bids = [
        {"price": Decimal("100"), "qty": Decimal("1")},
        {"price": Decimal("98"), "qty": Decimal("2")},
    ]

    asks = [
        {"price": Decimal("101"), "qty": Decimal("1")},
        {"price": Decimal("102"), "qty": Decimal("3")},
    ]

    update = [{
        "data": [{
            "bids": [{"price": Decimal("99"), "qty": Decimal("0")}],
            "asks": [],
        }]
    }]

    expected_bids = [
        {"price": Decimal("100"), "qty": Decimal("1")},
        {"price": Decimal("98"), "qty": Decimal("2")},
    ]

    orderbook = OrderBook(bids, asks)
    orderbook.update(update)
    assert orderbook.bids == expected_bids

def test_full_load():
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
    
        orderbook = OrderBook(bids, asks)
        orderbook.update(updates)

        expected_bids = [
            {"price": Decimal("48224.5"), "qty": Decimal("0.00058500")},
            {"price": Decimal("48224.1"), "qty": Decimal("0.00006000")},
            {"price": Decimal("48223.6"), "qty": Decimal("0.09350799")},
            {"price": Decimal("48223.3"), "qty": Decimal("0.01613624")},
            {"price": Decimal("48222.8"), "qty": Decimal("0.25845703")},
            {"price": Decimal("48222.1"), "qty": Decimal("0.28106243")},
            {"price": Decimal("48222.0"), "qty": Decimal("0.56866468")},
            {"price": Decimal("48221.7"), "qty": Decimal("0.00006000")},
            {"price": Decimal("48220.8"), "qty": Decimal("0.18534604")},
            {"price": Decimal("48220.7"), "qty": Decimal("0.47661159")},
        ]

        expected_asks = [
            {"price": Decimal("48224.6"), "qty": Decimal("0.19602447")},
            {"price": Decimal("48224.7"), "qty": Decimal("0.33800203")},
            {"price": Decimal("48225.2"), "qty": Decimal("0.26341710")},
            {"price": Decimal("48225.3"), "qty": Decimal("0.52026692")},
            {"price": Decimal("48226.1"), "qty": Decimal("0.48276010")},
            {"price": Decimal("48226.4"), "qty": Decimal("0.00006000")},
            {"price": Decimal("48227.2"), "qty": Decimal("0.00020000")},
            {"price": Decimal("48227.4"), "qty": Decimal("0.01566118")},
            {"price": Decimal("48227.6"), "qty": Decimal("0.23670288")},
            {"price": Decimal("48228.0"), "qty": Decimal("0.52477762")},
        ]

        assert orderbook.bids == expected_bids
        assert orderbook.asks == expected_asks
