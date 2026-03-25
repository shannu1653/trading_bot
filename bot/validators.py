def validate_input(symbol, side, order_type, quantity, price, stop_price=None):
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

    if order_type not in ["MARKET", "LIMIT", "STOP"]:
        raise ValueError("Order type must be MARKET, LIMIT, or STOP")

    if float(quantity) <= 0:
        raise ValueError("Quantity must be > 0")

    if order_type == "LIMIT":
        if price is None or float(price) <= 0:
            raise ValueError("LIMIT order needs valid price")

    if order_type == "STOP":
        if price is None or stop_price is None:
            raise ValueError("STOP order needs price and stop_price")