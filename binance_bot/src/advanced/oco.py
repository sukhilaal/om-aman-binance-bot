import sys
import sys
import os
import argparse

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils import BinanceClient, logger

def main():
    parser = argparse.ArgumentParser(description="Place OCO (Take Profit + Stop Loss) Orders")
    parser.add_argument('symbol', type=str, help="Trading Pair (e.g., BTC/USDT)")
    parser.add_argument('side', type=str, choices=['buy', 'sell'], help="Position Side (buy/sell)")
    parser.add_argument('quantity', type=float, help="Order Quantity")
    parser.add_argument('tp_price', type=float, help="Take Profit Price")
    parser.add_argument('sl_price', type=float, help="Stop Loss Price")
    parser.add_argument('--test', action='store_true', help="Dry run logic")

    args = parser.parse_args()
    symbol = args.symbol.upper()
    side = args.side.lower()
    
    # Logic:
    # If we are BUYING (Long), we want to SELL at TP (Higher) or SELL at SL (Lower).
    # If we are SELLING (Short), we want to BUY at TP (Lower) or BUY at SL (Higher).
    
    close_side = 'sell' if side == 'buy' else 'buy'
    
    logger.info(f"Starting OCO Strategy for {symbol} {side} position.")
    logger.info(f"Will place {close_side} orders: TP @ {args.tp_price}, SL @ {args.sl_price}")
    
    client = BinanceClient()
    
    if args.test:
        logger.info("[TEST MODE] Inputs validated.")
        return

    try:
        # Place Take Profit (Limit or Take Profit Market/Limit)
        # Using TAKE_PROFIT types for native triggers
        tp_params = {
            'stopPrice': float(args.tp_price),
            'reduceOnly': True
        }
        
        logger.info(f"Placing Take Profit Order ({close_side})...")
        # Typically TAKE_PROFIT (limit) or TAKE_PROFIT_MARKET
        # Let's use TAKE_PROFIT_MARKET for simplicity in this example to ensure fill, 
        # or TAKE_PROFIT with price if we want limit. Let's assume TP Market for guaranteed fill on trigger.
        tp_order = client.exchange.create_order(
            symbol=symbol,
            type='TAKE_PROFIT_MARKET',
            side=close_side,
            amount=float(args.quantity),
            params=tp_params
        )
        logger.info(f"TP Order Placed: {tp_order['id']}")

        # Place Stop Loss
        sl_params = {
            'stopPrice': float(args.sl_price),
            'reduceOnly': True
        }
        
        logger.info(f"Placing Stop Loss Order ({close_side})...")
        sl_order = client.exchange.create_order(
            symbol=symbol,
            type='STOP_MARKET',
            side=close_side,
            amount=float(args.quantity),
            params=sl_params
        )
        logger.info(f"SL Order Placed: {sl_order['id']}")
        
        # Note: In a real 'OCO', if one fills, we should cancel the other. 
        # Binance Futures allows multiple reduceOnly orders, but managing them (cancelling one if other hits)
        # usually requires a running process/websocket. 
        # For this CLI script, we just place both generic conditional orders.
        
    except Exception as e:
        logger.error(f"Execution failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
