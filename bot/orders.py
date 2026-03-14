import random
import time

def place_market_order(symbol, side, quantity):

    order = {
        "orderId": random.randint(10000, 99999),
        "symbol": symbol,
        "side": side,
        "type": "MARKET",
        "quantity": quantity,
        "status": "FILLED",
        "price": "Market Price",
        "timestamp": time.time()
    }

    return order


def place_limit_order(symbol, side, quantity, price):

    order = {
        "orderId": random.randint(10000, 99999),
        "symbol": symbol,
        "side": side,
        "type": "LIMIT",
        "quantity": quantity,
        "price": price,
        "status": "OPEN",
        "timestamp": time.time()
    }

    return order