import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """
    Configuration class to hold API keys and settings.
    """
    API_KEY = os.getenv('BINANCE_API_KEY')
    API_SECRET = os.getenv('BINANCE_API_SECRET')
    
    # Use Testnet by default for safety
    USE_TESTNET = os.getenv('USE_TESTNET', 'True').lower() == 'true'
    
    def __init__(self):
        if not self.API_KEY or not self.API_SECRET:
            # It's okay to warn here, but maybe we want to allow running without keys for help menus
            pass
