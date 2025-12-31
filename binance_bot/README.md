# Binance Futures Trading Bot

A CLI-based trading bot for Binance USDT-M Futures, supporting Market, Limit, and advanced orders (Stop-Limit, OCO, TWAP, Grid).

## Features
- **Core Orders**: Market and Limit orders with input validation.
- **Advanced Strategies**:
  - Stop-Limit: Trigger limits based on stop price.
  - OCO (One-Cancels-the-Other): Simulated via Take-Profit and Stop-Loss orders.
  - TWAP: Split large orders over time.
  - Grid: Deploy range-bound limit orders.
- **Robustness**: Structured logging to `bot.log` and console.
- **Safety**: Dry-run mode (`--test`) and Testnet support.

## Project Structure
```
src/
├── market_orders.py  # Market Order Logic
├── limit_orders.py   # Limit Order Logic
├── config.py         # App Configuration
├── utils.py          # Shared Utilities (Logger, Client)
└── advanced/
    ├── stop_limit.py
    ├── oco.py
    ├── twap.py
    └── grid_orders.py
```

## Setup

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure API Keys**
   Create a `.env` file in the root directory:
   ```env
   BINANCE_API_KEY=your_api_key
   BINANCE_API_SECRET=your_api_secret
   USE_TESTNET=True
   ```
   *(See `.env.example`)*

## Usage

**Note:** All scripts support a `--test` flag for dry-run verification.

### 1. Market Order
Place a market buy order for 0.001 BTC.
```bash
python src/market_orders.py BTC/USDT buy 0.001
```

### 2. Limit Order
Place a limit sell order for 0.001 BTC at 50,000 USDT.
```bash
python src/limit_orders.py BTC/USDT sell 0.001 50000 --tif GTC
```

### 3. Stop-Limit Order
Place a Stop-Limit order (Trigger: 49,000, Limit: 50,000).
```bash
python src/advanced/stop_limit.py BTC/USDT buy 0.001 50000 49000
```

### 4. OCO (Take Profit + Stop Loss)
Place TP at 55,000 and SL at 45,000 for a long position.
```bash
python src/advanced/oco.py BTC/USDT buy 0.001 55000 45000
```

### 5. TWAP Strategy
Buy 0.1 BTC over 5 minutes, split into 5 orders.
```bash
python src/advanced/twap.py BTC/USDT buy 0.1 5 5
```

### 6. Grid Strategy
Place 5 grid orders between 40,000 and 50,000.
```bash
python src/advanced/grid_orders.py BTC/USDT 40000 50000 5 0.001
```

## Logging
All activities are logged to `bot.log` with timestamps and severity levels.
