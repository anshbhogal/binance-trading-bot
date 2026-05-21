import logging
from .client import BinanceFuturesClient
from .validators import validate_order_input, validate_stop_price

logger = logging.getLogger("trading_bot.orders")

class OrderManager:
    def __init__(self):
        try:
            self.client = BinanceFuturesClient()
        except Exception as e:
            logger.error(f"Failed to initialize OrderManager: {e}")
            raise

    def execute_order(self, symbol, side, order_type, quantity, price=None, stop_price=None):
        try:
            # Validate input
            validate_order_input(symbol, side, order_type, quantity, price)
            
            if order_type.upper() == "STOP_MARKET":
                validate_stop_price(stop_price)
            
            # Place order
            response = self.client.place_futures_order(symbol, side, order_type, quantity, price, stop_price)
            
            # Summary of request
            summary = {
                "symbol": symbol.upper(),
                "side": side.upper(),
                "type": order_type.upper(),
                "quantity": quantity,
                "price": price if order_type.upper() == "LIMIT" else "N/A",
                "stop_price": stop_price if order_type.upper() == "STOP_MARKET" else "N/A"
            }
            
            return {
                "success": True,
                "request_summary": summary,
                "response_details": {
                    "orderId": response.get("orderId") or response.get("algoId"),
                    "status": response.get("status") or response.get("algoStatus"),
                    "executedQty": response.get("executedQty") or "0.0000",
                    "avgPrice": response.get("avgPrice") or response.get("price") or response.get("triggerPrice")
                }
            }
        except ValueError as e:
            logger.error(f"Validation error: {e}")
            return {"success": False, "error": str(e)}
        except Exception as e:
            logger.error(f"Order execution failed: {e}")
            return {"success": False, "error": str(e)}
