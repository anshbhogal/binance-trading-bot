# Simplified Trading Bot (Binance Futures Testnet)

This is a Python-based trading bot that can place Market and Limit orders on the Binance Futures Testnet (USDT-M).

## Features
- Place Market and Limit orders (BUY/SELL).
- Input validation for symbol, side, type, quantity, and price.
- Structured code: separate client, order management, and CLI layers.
- Logging of all API requests, responses, and errors to `bot.log`.
- Error handling for API and network failures.

## Setup

1. **Clone the repository** (or unzip the folder).
2. **Create a virtual environment** (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Configure API Keys**:
   Create a `.env` file in the root directory and add your Binance Futures Testnet API credentials:
   ```env
   BINANCE_API_KEY=your_api_key_here
   BINANCE_API_SECRET=your_api_secret_here
   ```

## Usage

Run the bot using the `cli.py` script.

### Examples

#### Place a Market BUY order:
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

#### Place a Limit SELL order:
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 65000
```

#### Place a Stop Market BUY order (Bonus):
```bash
python cli.py --symbol BTCUSDT --side BUY --type STOP_MARKET --quantity 0.001 --stop-price 50000
```

### Options
- `--symbol`: Trading symbol (e.g., BTCUSDT).
- `--side`: BUY or SELL.
- `--type`: MARKET, LIMIT, or STOP_MARKET.
- `--quantity`: Quantity to trade.
- `--price`: Required only for LIMIT orders.
- `--stop-price`: Required only for STOP_MARKET orders.

## Project Structure
- `bot/`: Core logic.
  - `client.py`: Binance client wrapper.
  - `orders.py`: Order placement logic.
  - `validators.py`: Input validation.
  - `logging_config.py`: Logging setup.
- `cli.py`: CLI entry point.
- `.env`: API credentials (not included in repo).
- `requirements.txt`: Project dependencies.
- `bot.log`: Log file.

## Assumptions
- The bot is designed specifically for the Binance Futures Testnet (USDT-M).
- `python-binance` library is used for API interactions.
- User has sufficient balance in their Testnet account for the orders they place.
