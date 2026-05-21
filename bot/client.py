import os
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException
from dotenv import load_dotenv
import logging

load_dotenv()

logger = logging.getLogger("trading_bot.client")

class BinanceFuturesClient:
    def __init__(self):
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")
        
        if not self.api_key or not self.api_secret:
            logger.error("API Key or Secret not found in environment variables.")
            raise ValueError("API Key and Secret must be provided in .env file.")

        # Initialize the client with testnet=True
        try:
            self.client = Client(self.api_key, self.api_secret, testnet=True)
            # Verify connectivity
            self.client.futures_ping()
            logger.info("Successfully connected to Binance Futures Testnet.")
        except Exception as e:
            logger.error(f"Failed to initialize Binance Client: {e}")
            raise

    def place_futures_order(self, symbol, side, order_type, quantity, price=None, stop_price=None):
        try:
            params = {
                "symbol": symbol.upper(),
                "side": side.upper(),
                "type": order_type.upper(),
                "quantity": quantity,
            }

            if order_type.upper() == "LIMIT":
                if price is None:
                    raise ValueError("Price is required for LIMIT orders.")
                params["price"] = price
                params["timeInForce"] = "GTC"

            if order_type.upper() == "STOP_MARKET":
                if stop_price is None:
                    raise ValueError("Stop price is required for STOP_MARKET orders.")
                params["stopPrice"] = stop_price

            logger.info(f"Placing {order_type} {side} order for {symbol} with quantity {quantity}, price {price}, stop_price {stop_price}")
            
            response = self.client.futures_create_order(**params)
            
            logger.debug(f"API Response: {response}")
            return response

        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e.status_code} - {e.message}")
            raise
        except BinanceOrderException as e:
            logger.error(f"Binance Order Error: {e.message}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error placing order: {e}")
            raise
