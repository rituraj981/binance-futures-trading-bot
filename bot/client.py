# trading_bot/bot/client.py
import os
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from bot.logging_config import logger
from dotenv import load_dotenv

load_dotenv()


class BinanceTestnetClient:
    """Client wrapper to manage Binance Futures Testnet connection."""

    def __init__(self):
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        if not api_key or not api_secret:
            logger.critical("API credentials missing. Please configure the .env file.")
            raise ValueError("BINANCE_API_KEY and BINANCE_API_SECRET are required.")

        try:
            # Proper Futures Testnet initialization
            self.client = Client(api_key, api_secret, testnet=True)
            logger.info("Binance Futures Testnet Client initialized successfully.")

        except BinanceAPIException as e:
            logger.error(f"Binance API Authentication Error: {e.message}")
            raise

        except BinanceRequestException as e:
            logger.error(f"Network Error while connecting to Binance: {e.message}")
            raise

        except Exception as e:
            logger.error(f"Unexpected error initializing client: {str(e)}")
            raise