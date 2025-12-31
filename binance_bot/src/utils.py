import logging
import ccxt
import sys
from config import Config

# --- Logging Setup ---
def setup_logger(name='binance_bot', log_file='bot.log'):
    """
    Sets up a structured logger that writes to both file and console.
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    
    # Check if handlers are already added to avoid duplicates
    if not logger.handlers:
        # File Handler
        fh = logging.FileHandler(log_file)
        fh.setLevel(logging.INFO)
        fh_formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        fh.setFormatter(fh_formatter)
        
        # Console Handler
        ch = logging.StreamHandler(sys.stdout)
        ch.setLevel(logging.INFO)
        ch_formatter = logging.Formatter('%(levelname)s: %(message)s')
        ch.setFormatter(ch_formatter)
        
        logger.addHandler(fh)
        logger.addHandler(ch)
        
    return logger

logger = setup_logger()

# --- Binance Client ---
class BinanceClient:
    def __init__(self):
        self.config = Config()
        self.exchange = ccxt.binanceusdm({
            'apiKey': self.config.API_KEY,
            'secret': self.config.API_SECRET,
            'options': {
                'defaultType': 'future', 
            }
        })
        
        if self.config.USE_TESTNET:
            logger.info("Using Binance Futures TESTNET")
            self.exchange.set_sandbox_mode(True)
            
    def validate_inputs(self, symbol, quantity, price=None):
        """
        Basic input validation.
        """
        if not symbol or '/' not in symbol:
            raise ValueError(f"Invalid symbol format: {symbol}. Expected format 'BTC/USDT'.")
        
        try:
            qty = float(quantity)
            if qty <= 0:
                raise ValueError("Quantity must be positive.")
        except ValueError:
            raise ValueError(f"Invalid quantity: {quantity}")
            
        if price is not None:
            try:
                p = float(price)
                if p <= 0:
                    raise ValueError("Price must be positive.")
            except ValueError:
                raise ValueError(f"Invalid price: {price}")

    def create_market_order(self, symbol, side, quantity):
        try:
            self.validate_inputs(symbol, quantity)
            logger.info(f"Placing MARKET {side} order for {quantity} {symbol}...")
            order = self.exchange.create_order(symbol, 'market', side, float(quantity))
            logger.info(f"Order Success: {order['id']} - Status: {order['status']}")
            return order
        except Exception as e:
            logger.error(f"Failed to place market order: {e}")
            raise

    def create_limit_order(self, symbol, side, quantity, price, time_in_force='GTC'):
        try:
            self.validate_inputs(symbol, quantity, price)
            params = {'timeInForce': time_in_force}
            logger.info(f"Placing LIMIT {side} order for {quantity} {symbol} at {price}...")
            order = self.exchange.create_order(symbol, 'limit', side, float(quantity), float(price), params)
            logger.info(f"Order Success: {order['id']} - Status: {order['status']}")
            return order
        except Exception as e:
            logger.error(f"Failed to place limit order: {e}")
            raise

    # For Advanced Orders, we might need more specific methods or just use generic fetch/create
    def get_ticker_price(self, symbol):
        ticker = self.exchange.fetch_ticker(symbol)
        return ticker['last']
