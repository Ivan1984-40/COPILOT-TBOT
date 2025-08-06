from config import (
    TICKER, SELL_ACCOUNT_ID, BUY_ACCOUNT_ID, INVEST_GRPC_API,
    SELL_ACCOUNT_NAME_FOR_LOG, BUY_ACCOUNT_NAME_FOR_LOG,
    LOTS, GRID_INTERVAL, PLACE_INITIAL_MARKET_ORDER,
    INTERVAL_CHECK, CHECK_GRID_INTERVAL_SECONDS,
    STATE_FILE_PATH, ORDER_LOG_FILE_PATH, ORDER_STREAM_LOG_FILE_PATH,
    MAX_DAILY_LOSS_RUB_SELL, MAX_DAILY_LOSS_RUB_BUY,
    MAX_FREE_MARGIN_RUB, END_OF_SESSION_REDUCTION_TIME,
    ACCOUNT_FOR_TRADING, LOG_LEVEL_SETTING,
    MOSCOW_TZ, TRADING_START_TIME, TRADING_END_TIME,
    EXT_TRADING_START_TIME, EXT_TRADING_END_TIME,
    ENABLE_TREND_FILTERING, TREND_CHECK_INTERVAL_SECONDS, TREND_THRESHOLD_PERCENT
)
from utils.logger import get_logger
from accounts.buy_account import BuyAccountManager
from accounts.sell_account import SellAccountManager
from orders.manager import OrderManager
from market.data_stream import MarketDataStream
from market.trend_filter import TrendFilter

class TradingBot:
    def __init__(self, config=None):
        self.logger = get_logger("COPILOT_BUY_SELL")
        self.running = False
        self.config = config

        self.sell_account_manager = SellAccountManager()
        self.buy_account_manager = BuyAccountManager()
        self.order_manager = OrderManager()
        self.market_data_stream = MarketDataStream()
        self.trend_filter = TrendFilter()

    def run(self):
        self.logger.info(f"Запуск торгового бота для тикера {TICKER}")
        self.running = True

        # Пример работы со стримом
        self.market_data_stream.connect()
        last_price = self.market_data_stream.get_last_price(TICKER)
        self.logger.info(f"Текущая цена {TICKER}: {last_price}")

        # Пример вызова фильтрации по тренду
        trend = self.trend_filter.check_trend(last_price if last_price else 1)
        self.logger.info(f"Результат фильтрации по тренду: {trend}")

        self.stop()

    def stop(self):
        self.logger.info("Остановка бота...")
        self.market_data_stream.disconnect()
        self.running = False