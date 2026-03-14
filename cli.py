import argparse
import logging

from bot.client import APIClient
from bot.orders import place_market_order, place_limit_order
from bot.validators import validate_side, validate_type
from bot.logging_config import setup_logging

# Setup logging
setup_logging()

# Connect API Client
client = APIClient()
client.connect()

# CLI Argument Parser
parser = argparse.ArgumentParser(description="Simple Trading Bot")

parser.add_argument("--symbol", required=True, help="Trading pair (example: BTCUSDT)")
parser.add_argument("--side", required=True, help="BUY or SELL")
parser.add_argument("--type", required=True, help="MARKET or LIMIT")
parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
parser.add_argument("--price", type=float, help="Price (required for LIMIT order)")

args = parser.parse_args()

# Validate user input
validate_side(args.side)
validate_type(args.type)

print("\nOrder Request Summary")
print("----------------------")
print(f"Symbol   : {args.symbol}")
print(f"Side     : {args.side}")
print(f"Type     : {args.type}")
print(f"Quantity : {args.quantity}")

if args.price:
    print(f"Price    : {args.price}")

# Execute order
if args.type == "MARKET":

    order = place_market_order(
        args.symbol,
        args.side,
        args.quantity
    )

else:

    if args.price is None:
        raise ValueError("Price is required for LIMIT orders")

    order = place_limit_order(
        args.symbol,
        args.side,
        args.quantity,
        args.price
    )

print("\nOrder Response")
print("----------------------")
print(order)

# Log result
logging.info(f"Order executed successfully: {order}")