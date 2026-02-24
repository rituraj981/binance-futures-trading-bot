# trading_bot/bot/validators.py
from bot.logging_config import logger


def validate_positive_float(value: float, field_name: str) -> float:
    try:
        val = float(value)
        if val <= 0:
            raise ValueError(f"{field_name} must be greater than 0.")
        return val
    except (ValueError, TypeError):
        logger.error(f"Validation Error: Invalid {field_name} ('{value}')")
        raise ValueError(f"{field_name} must be a positive number.")


def validate_order_inputs(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float = None,
):
    if not symbol or not isinstance(symbol, str) or len(symbol) < 4:
        raise ValueError("Symbol must be valid (e.g., BTCUSDT).")

    side = side.upper()
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL.")

    order_type = order_type.upper()
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Order type must be MARKET or LIMIT.")

    validate_positive_float(quantity, "Quantity")

    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders.")
        validate_positive_float(price, "Price")

    return True