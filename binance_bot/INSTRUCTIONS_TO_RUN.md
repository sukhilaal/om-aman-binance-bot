# Instructions to Run

Here are the direct commands to run the bot in different modes.

**Prerequisite:**
Ensure you have installed dependencies:
```bash
pip install -r requirements.txt
```

---

## 1. Market Order
Use this to buy or sell immediately at the best available price.
```bash
# Syntax: python src/market_orders.py [SYMBOL] [SIDE] [QUANTITY]
python src/market_orders.py BTC/USDT buy 0.001
```

## 2. Limit Order
Use this to buy or sell at a specific price.
```bash
# Syntax: python src/limit_orders.py [SYMBOL] [SIDE] [QUANTITY] [PRICE]
python src/limit_orders.py BTC/USDT sell 0.001 50000
```

## 3. Stop-Limit Order (Advanced)
Trigger a limit order when the price hits a stop level.
```bash
# Syntax: python src/advanced/stop_limit.py [SYMBOL] [SIDE] [QUANTITY] [LIMIT_PRICE] [STOP_PRICE]
python src/advanced/stop_limit.py BTC/USDT buy 0.001 50000 49000
```

## 4. OCO Order (Advanced)
One-Cancels-the-Other: Sets a Take Profit and a Stop Loss simultaneously.
```bash
# Syntax: python src/advanced/oco.py [SYMBOL] [SIDE] [QUANTITY] [TP_PRICE] [SL_PRICE]
python src/advanced/oco.py BTC/USDT buy 0.001 55000 45000
```

## 5. TWAP Strategy (Advanced)
Split a large order into smaller chunks over time.
```bash
# Syntax: python src/advanced/twap.py [SYMBOL] [SIDE] [TOTAL_QTY] [DURATION_MINUTES] [ORDER_COUNT]
python src/advanced/twap.py BTC/USDT buy 0.1 5 5
```

## 6. Grid Strategy (Advanced)
Place multiple limit orders within a price range.
```bash
# Syntax: python src/advanced/grid_orders.py [SYMBOL] [LOWER_PRICE] [UPPER_PRICE] [GRID_COUNT] [QTY_PER_GRID]
python src/advanced/grid_orders.py BTC/USDT 40000 50000 5 0.001
```

---

**Note:** Append `--test` to any command to run in **Dry Run Mode** (no real orders sent).
Example:
```bash
python src/market_orders.py BTC/USDT buy 0.001 --test
```
