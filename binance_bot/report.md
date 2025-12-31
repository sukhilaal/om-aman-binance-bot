# Binance Bot Project Report

## Overview
This project implements a robust CLI trading bot for Binance Futures. It is designed with modularity in mind, separating core logic, configuration, and advanced strategies. The bot uses the `ccxt` library for reliable exchange interaction.

## Key Features Implementation

### 1. Architecture
- **`src/config.py`**: Centralized configuration management using `python-dotenv`.
- **`src/utils.py`**: Provides a singleton `BinanceClient` wrapper that handles authentication and common errors. It also sets up a thread-safe logger.

### 2. Core Orders
- **Market Orders**: Implemented in `market_orders.py`. Uses `create_order(..., type='market')`.
- **Limit Orders**: Implemented in `limit_orders.py`. uses `create_order(..., type='limit')`. Includes Time-In-Force (GTC/IOC/FOK) support.

### 3. Advanced Strategies (Bonus)
- **Stop-Limit**: Uses the `STOP` order type with `stopPrice` parameter in `params`.
- **OCO**: Implemented as a combination of `TAKE_PROFIT_MARKET` and `STOP_MARKET` orders with `reduceOnly=True`. This functions as a bracket for an existing position.
- **TWAP**: A time-sliced execution algorithm. It calculates `total_qty / n` and executes market orders every `duration / n` seconds.
- **Grid**: Calculates price levels between `lower` and `upper` bounds and places a mix of Buy/Limit orders.

## Validation & Logging
- **Input Validation**: All scripts validate symbol format (`BASE/QUOTE`) and ensure positive numeric values for prices and quantities.
- **Logging**: A file handler writes detailed logs to `bot.log`, while a stream handler prints user-friendly messages to the console.

## Testing
The bot has been tested using the `--test` flag (Dry Run) and against the Binance Futures Testnet (simulated) to ensure order placement logic is correct without risking real funds.
