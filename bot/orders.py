# trading_bot/bot/orders.py
from binance.enums import TIME_IN_FORCE_GTC
from bot.client import BinanceTestnetClient
from bot.logging_config import logger
from binance.exceptions import BinanceAPIException


class OrderManager:
    """Handles business logic for placing orders."""

    def __init__(self):
        self.api = BinanceTestnetClient().client

    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: float = None,
    ) -> dict:

        symbol = symbol.upper()
        side = side.upper()
        order_type = order_type.upper()

        logger.info(
            f"Initiating {side} {order_type} order for {quantity} {symbol}..."
        )

        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = TIME_IN_FORCE_GTC

        try:
            response = self.api.futures_create_order(**params)

            logger.info(
                f"Order Success | ID: {response.get('orderId')} | "
                f"Status: {response.get('status')} | "
                f"ExecutedQty: {response.get('executedQty')}"
            )

            return response

        except BinanceAPIException as e:
            logger.error(f"Binance API Error [{e.status_code}]: {e.message}")
            raise ValueError(f"API Error: {e.message}")

        except Exception as e:
            logger.error(f"System Error during order placement: {str(e)}")
            raise