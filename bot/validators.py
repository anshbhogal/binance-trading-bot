import logging

logger = logging.getLogger("trading_bot.validators")

def validate_order_input(symbol, side, order_type, quantity, price=None):
    if not symbol:
        raise ValueError("Symbol is required (e.g., BTCUSDT).")
    
    if side.upper() not in ["BUY", "SELL"]:
        raise ValueError("Side must be either BUY or SELL.")
    
    if order_type.upper() not in ["MARKET", "LIMIT", "STOP_MARKET"]:
        raise ValueError("Order type must be MARKET, LIMIT, or STOP_MARKET.")
    
    try:
        qty = float(quantity)
    except ValueError:
        raise ValueError("Quantity must be a valid number.")
    
    if qty <= 0:
        raise ValueError("Quantity must be greater than zero.")

    if order_type.upper() in ["LIMIT", "STOP_MARKET"]:
        if order_type.upper() == "LIMIT" and price is None:
            raise ValueError("Price is required for LIMIT orders.")
        
        # We'll use a generic validation for stop_price in the manager/cli
        # but here we just ensure if it's LIMIT, price exists.
        if price:
            try:
                p = float(price)
                if p <= 0:
                    raise ValueError("Price must be greater than zero.")
            except ValueError:
                raise ValueError("Price must be a valid number.")
    
    return True

def validate_stop_price(stop_price):
    if stop_price is None:
        raise ValueError("Stop Price is required for STOP_MARKET orders.")
    try:
        sp = float(stop_price)
        if sp <= 0:
            raise ValueError("Stop Price must be greater than zero.")
    except ValueError:
        raise ValueError("Stop Price must be a valid number.")
    return True
