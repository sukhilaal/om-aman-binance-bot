import sys
import argparse
from utils import BinanceClient, logger

def main():
    parser = argparse.ArgumentParser(description="Place a Market Order on Binance Futures")
    parser.add_argument('symbol', type=str, help="Trading Pair (e.g., BTC/USDT)")
    parser.add_argument('side', type=str, choices=['buy', 'sell'], help="Order Side (buy/sell)")
    parser.add_argument('quantity', type=float, help="Order Quantity")
    parser.add_argument('--test', action='store_true', help="Dry run logic (do not send order)")

    args = parser.parse_args()
    
    # Normalize inputs
    symbol = args.symbol.upper()
    side = args.side.lower()
    
    logger.info(f"Starting Market Order Script: {symbol} {side} {args.quantity}")
    
    client = BinanceClient()

    if args.test:
        logger.info("[TEST MODE] Inputs validated. No order sent.")
        try:
            client.validate_inputs(symbol, args.quantity)
            logger.info("Validation Successful.")
        except Exception as e:
            logger.error(f"Validation Failed: {e}")
        return

    try:
        order = client.create_market_order(symbol, side, args.quantity)
        print(f"Market Order Placed Successfully: ID {order['id']}")
    except Exception as e:
        logger.error(f"Execution failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
