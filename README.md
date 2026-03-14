# Binance Futures Trading Bot

## Setup

1. Clone repository
2. Install dependencies

pip install -r requirements.txt

3. Add API keys in .env file

## Run Market Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

## Run Limit Order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000