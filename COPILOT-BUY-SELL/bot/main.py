import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from bot.trading_bot import TradingBot

def main():
    bot = TradingBot()
    bot.run()

if __name__ == "__main__":
    main()