# Binance Futures Testnet Trading Bot
A robust, Object-Oriented Command Line Interface (CLI) application for placing `MARKET` and `LIMIT` orders on the Binance Futures Testnet (USDT-M). Built as a technical assignment for the Python Developer Intern role.

## Features
----------------
- **Strict Environment Isolation:** Connects securely and exclusively to the Binance Futures Testnet (`https://testnet.binancefuture.com`).
- **Enhanced CLI UX:** Built with `Click` for a user-friendly terminal experience, featuring styled success/error messages and prompt fallbacks.
- **Robust Validation:** Pre-validates all user inputs (symbols, positive floats, required fields) before initiating API calls to prevent unnecessary network requests.
- **Professional Logging:** Implements a `RotatingFileHandler` to record all requests, responses, and errors cleanly in `trading.log` without cluttering the console.
- **Clean Architecture:** Strictly separates the API client layer, business logic (orders), and presentation layer (CLI).

## Project Structure
--------------------------
```text
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py         # Singleton Binance API client wrapper
│   ├── orders.py         # Business logic for formatting and placing orders
│   ├── validators.py     # Input sanitization and error throwing
│   └── logging_config.py # Rotating file logger configuration
├── .env
├── cli.py                # Main entry point and CLI interface
├── requirements.txt      # Frozen dependencies
└── README.md             # Project documentation


## Setup Instructions
--------------------------
1. Extract the project
- Navigate to the extracted trading_bot directory in your terminal: 
- Bash: cd trading_bot

2. Create and activate a Virtual Environment

- Bash:
  # Windows
  python -m venv venv
  venv\Scripts\activate

  # macOS/Linux
  python3 -m venv venv
  source venv/bin/activate

3. Install Dependencies
- Bash: pip install -r requirements.txt

4. Configure Environment Variables
- Create a .env file in the root directory (trading_bot/) and add your Binance Futures Testnet API credentials.
(Note: Do not wrap the keys in quotes and ensure there are no trailing spaces).

  BINANCE_API_KEY=your_testnet_api_key_here
  BINANCE_API_SECRET=your_testnet_secret_key_here


## How to Run Examples
---------------------------
- The bot is executed via cli.py. Here are examples of how to place orders.
- Note: Binance Futures requires a minimum notional value (Quantity × Price) of 100 USDT per order.

# Example 1: Place a MARKET BUY Order
  - Bash: python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.005

# Example 2: Place a LIMIT SELL Order
  - Bash python cli.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.005 --price 100000

# Example 3: Trigger Validation Error (Testing)
  - Bash: python cli.py --symbol BTCUSDT --side BUY --type LIMIT --qty -1 --price 50000

## Assumptions Made
---------------------------
1. Target Environment: The user is interacting exclusively with the USDT-M Futures Testnet.

2. Notional Value: The user is aware of Binance's minimum notional value rule (total trade value must be >= $100) and will provide sufficient quantities.

3. Limit Orders: All LIMIT orders are submitted with a default Time-In-Force of GTC (Good Till Cancelled).

4. Security: The .env file is used for secure API key management and is assumed to be excluded from version control (e.g., via .gitignore).

