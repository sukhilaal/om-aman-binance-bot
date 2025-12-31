import sys
import time
import argparse
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils import BinanceClient, logger

def main():
    parser = argparse.ArgumentParser(description="Execute TWAP (Time-Weighted Average Price) Strategy")
    parser.add_argument('symbol', type=str, help="Trading Pair (e.g., BTC/USDT)")
    parser.add_argument('side', type=str, choices=['buy', 'sell'], help="Order Side (buy/sell)")
    parser.add_argument('total_quantity', type=float, help="Total Quantity to Trade")
    parser.add_argument('duration_minutes', type=int, help="Total Duration in Minutes")
    parser.add_argument('order_count', type=int, help="Number of splits (orders)")
    parser.add_argument('--test', action='store_true', help="Dry run logic")

    args = parser.parse_args()
    
    symbol = args.symbol.upper()
    side = args.side.lower()
    
    qty_per_order = args.total_quantity / args.order_count
    interval_seconds = (args.duration_minutes * 60) / args.order_count
    
    logger.info(f"Starting TWAP Strategy: {symbol} {side}")
    logger.info(f"Total: {args.total_quantity} | Orders: {args.order_count} | Size/Order: {qty_per_order:.4f}")
    logger.info(f"Interval: {interval_seconds:.2f}s | Total Duration: {args.duration_minutes}m")
    
    client = BinanceClient()
    
    if args.test:
        logger.info("[TEST MODE] Inputs validated. Exiting.")
        return

    try:
        for i in range(args.order_count):
            logger.info(f"--- TWAP Order {i+1}/{args.order_count} ---")
            order = client.create_market_order(symbol, side, qty_per_order)
            logger.info(f"Filled {qty_per_order} {symbol}. Sleeping for {interval_seconds:.2f}s...")
            
            if i < args.order_count - 1:
                time.sleep(interval_seconds)
                
        logger.info("TWAP Strategy Completed Successfully.")
        
    except Exception as e:
        logger.error(f"TWAP Interrupted/Failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
