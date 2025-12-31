import sys
import sys
import os
import argparse

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils import BinanceClient, logger

def main():
    parser = argparse.ArgumentParser(description="Place Grid Orders (Range Trading)")
    parser.add_argument('symbol', type=str, help="Trading Pair (e.g., BTC/USDT)")
    parser.add_argument('lower_price', type=float, help="Lower Price Range")
    parser.add_argument('upper_price', type=float, help="Upper Price Range")
    parser.add_argument('grids', type=int, help="Number of Grids (Orders)")
    parser.add_argument('quantity_per_grid', type=float, help="Quantity per Order")
    parser.add_argument('--test', action='store_true', help="Dry run logic")

    args = parser.parse_args()
    symbol = args.symbol.upper()
    
    # Calculate price step
    price_range = args.upper_price - args.lower_price
    if price_range <= 0:
        logger.error("Upper price must be higher than lower price.")
        sys.exit(1)
        
    step = price_range / (args.grids - 1) if args.grids > 1 else 0
    
    logger.info(f"Starting Grid Strategy: {symbol}")
    logger.info(f"Range: {args.lower_price} - {args.upper_price} | Grids: {args.grids} | Step: {step:.2f}")
    
    client = BinanceClient()

    if args.test:
        logger.info("[TEST MODE] Grid calculated:")
        current_price = args.lower_price
        for i in range(args.grids):
            logger.info(f"Grid {i+1}: Price {current_price:.2f} | Qty {args.quantity_per_grid}")
            current_price += step
        return

    try:
        # Example Grid Logic:
        # Place BUY Limit orders below current market price
        # Place SELL Limit orders above current market price
        # For simplicity, this script sets up the Initial Grid Deployment.
        # It creates orders at every grid line. 
        # CAUTION: This might place orders that fill immediately if within spread.
        
        market_price = client.get_ticker_price(symbol)
        logger.info(f"Current Market Price: {market_price}")
        
        current_price = args.lower_price
        for i in range(args.grids):
            side = 'buy' if current_price < float(market_price) else 'sell'
            
            # Skip if too close to market price to avoid immediate taker fill fees if purely intended as maker,
            # but for this assignment, we just place the limits.
            
            logger.info(f"Placing Grid {i+1}/{args.grids} ({side}) @ {current_price:.2f}")
            try:
                client.create_limit_order(symbol, side, args.quantity_per_grid, current_price)
            except Exception as order_error:
                logger.error(f"Failed to place grid order at {current_price}: {order_error}")
            
            current_price += step
            
        logger.info("Grid Deployment Completed.")
        
    except Exception as e:
        logger.error(f"Grid Strategy Failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
