import sys
import sys
import os
import argparse

# Allow importing from parent directory
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils import BinanceClient, logger

def main():
    parser = argparse.ArgumentParser(description="Place a Stop-Limit Order on Binance Futures")
    parser.add_argument('symbol', type=str, help="Trading Pair (e.g., BTC/USDT)")
    parser.add_argument('side', type=str, choices=['buy', 'sell'], help="Order Side (buy/sell)")
    parser.add_argument('quantity', type=float, help="Order Quantity")
    parser.add_argument('price', type=float, help="Limit Price")
    parser.add_argument('stop_price', type=float, help="Trigger Price (Stop Price)")
    parser.add_argument('--test', action='store_true', help="Dry run logic")

    args = parser.parse_args()
    
    symbol = args.symbol.upper()
    side = args.side.lower()
    
    logger.info(f"Starting Stop-Limit Order: {symbol} {side} {args.quantity} @ {args.price}, Stop: {args.stop_price}")
    
    client = BinanceClient()

    if args.test:
        logger.info("[TEST MODE] Inputs validated. No order sent.")
        return

    try:
        # Binance Futures Stop-Limit
        # We need to send 'STOP' type, with stopPrice and price.
        params = {
            'stopPrice': float(args.stop_price),
            # Type usually needs to be STOP or TAKE_PROFIT for limit-stop orders
            # But ccxt maps 'stop_limit' often. Let's send specific params to be safe.
        }
        
        # In ccxt for binance futures:
        # type='STOP' means Stop Limit
        # type='STOP_MARKET' means Stop Market
        
        logger.info(f"Placing STOP-LIMIT {side} order...")
        order = client.exchange.create_order(
            symbol=symbol,
            type='STOP', 
            side=side,
            amount=float(args.quantity),
            price=float(args.price),
            params=params
        )
        logger.info(f"Stop-Limit Order Placed: {order['id']}")
        
    except Exception as e:
        logger.error(f"Execution failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
