import sys
import argparse
from utils import BinanceClient, logger

def main():
    parser = argparse.ArgumentParser(description="Place a Limit Order on Binance Futures")
    parser.add_argument('symbol', type=str, help="Trading Pair (e.g., BTC/USDT)")
    parser.add_argument('side', type=str, choices=['buy', 'sell'], help="Order Side (buy/sell)")
    parser.add_argument('quantity', type=float, help="Order Quantity")
    parser.add_argument('price', type=float, help="Limit Price")
    parser.add_argument('--tif', type=str, default='GTC', choices=['GTC', 'IOC', 'FOK'], help="Time In Force")
    parser.add_argument('--test', action='store_true', help="Dry run logic (do not send order)")

    args = parser.parse_args()
    
    symbol = args.symbol.upper()
    side = args.side.lower()

    logger.info(f"Starting Limit Order Script: {symbol} {side} {args.quantity} @ {args.price}")

    client = BinanceClient()

    if args.test:
        logger.info("[TEST MODE] Inputs validated. No order sent.")
        try:
            client.validate_inputs(symbol, args.quantity, args.price)
            logger.info("Validation Successful.")
        except Exception as e:
            logger.error(f"Validation Failed: {e}")
        return

    try:
        order = client.create_limit_order(symbol, side, args.quantity, args.price, args.tif)
        print(f"Limit Order Placed Successfully: ID {order['id']}")
    except Exception as e:
        logger.error(f"Execution failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
