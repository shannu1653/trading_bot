import argparse
from bot.client import get_client
from bot.orders import place_order
from bot.validators import validate_input
from bot.logging_config import setup_logging
import logging

# Setup logging
setup_logging()

# CLI arguments
parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")

parser.add_argument("--symbol", required=True, help="Trading pair (e.g., BTCUSDT)")
parser.add_argument("--side", required=True, help="BUY or SELL")
parser.add_argument("--type", required=True, help="MARKET / LIMIT / STOP")
parser.add_argument("--quantity", required=True, help="Order quantity")
parser.add_argument("--price", required=False, help="Price for LIMIT/STOP")
parser.add_argument("--stop_price", required=False, help="Stop price for STOP")

args = parser.parse_args()

try:
    # ✅ FIX: pass stop_price also
    validate_input(
        args.symbol,
        args.side,
        args.type,
        args.quantity,
        args.price,
        args.stop_price
    )

    client = get_client()

    print("\n📌 Order Request Summary")
    print(f"Symbol: {args.symbol}")
    print(f"Side: {args.side}")
    print(f"Type: {args.type}")
    print(f"Quantity: {args.quantity}")
    print(f"Price: {args.price}")
    print(f"Stop Price: {args.stop_price}")

    print("\n⏳ Placing order...")

    # ✅ FIX: pass stop_price here too
    order = place_order(
        client,
        args.symbol,
        args.side,
        args.type,
        args.quantity,
        args.price,
        args.stop_price
    )

    if "error" in order:
        print("\n❌ Error:", order["error"])
        logging.error(order["error"])
    else:
        print("\n✅ Order Success")
        print("Order ID:", order.get("orderId"))
        print("Status:", order.get("status"))
        print("Executed Qty:", order.get("executedQty"))
        print("Avg Price:", order.get("avgPrice"))

        logging.info(order)

except Exception as e:
    print("\n❌ Exception:", str(e))
    logging.error(str(e))