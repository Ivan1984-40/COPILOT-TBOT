import os
from decimal import Decimal
from datetime import time
import pytz
from dotenv import load_dotenv
import os


load_dotenv()  # Загружает переменные из файла .env

API_TOKEN = os.getenv("TINKOFF_API_TOKEN")
ACCOUNT_ID_BUY = os.getenv("TINKOFF_ACCOUNT_ID_BUY")
ACCOUNT_ID_SELL = os.getenv("TINKOFF_ACCOUNT_ID_SELL")

if not API_TOKEN:
    raise Exception("API_TOKEN is not set or could not be loaded from .env")




# ====================== НАСТРОЙКИ ======================
TICKER = 'MTLR'
# =================================================================================
API_TOKEN = os.getenv("TINKOFF_API_TOKEN", "")
SELL_ACCOUNT_ID = os.getenv("TINKOFF_ACCOUNT_ID_SELL", "")
BUY_ACCOUNT_ID = os.getenv("TINKOFF_ACCOUNT_ID_BUY", "")
# =================================================================================
INVEST_GRPC_API = "invest-public-api.tinkoff.ru:443"
# =================================================================================
SELL_ACCOUNT_NAME_FOR_LOG = "SELL_ACCOUNT"
BUY_ACCOUNT_NAME_FOR_LOG = "BUY_ACCOUNT"
# =================================================================================
LOTS = 1
GRID_INTERVAL = Decimal('0.25')
PLACE_INITIAL_MARKET_ORDER = True
INTERVAL_CHECK = 10
CHECK_GRID_INTERVAL_SECONDS = 20
STATE_FILE_PATH = 'bot_state.json'
ORDER_LOG_FILE_PATH = 'order_log.json'
ORDER_STREAM_LOG_FILE_PATH = 'order_stream_log.json'
MAX_DAILY_LOSS_RUB_SELL = Decimal('500')
MAX_DAILY_LOSS_RUB_BUY = Decimal('500')
MAX_FREE_MARGIN_RUB = Decimal('500')
END_OF_SESSION_REDUCTION_TIME = time(23, 45, 0)
ACCOUNT_FOR_TRADING = 3
LOG_LEVEL_SETTING = "DEBUG"
# ====================== НАСТРОЙКИ ТОРГОВЫХ ЧАСОВ (для Московской биржи) ======================
MOSCOW_TZ = pytz.timezone('Europe/Moscow')
TRADING_START_TIME = time(7, 0, 0)
TRADING_END_TIME = time(18, 45, 0)
EXT_TRADING_START_TIME = time(19, 0, 0)
EXT_TRADING_END_TIME = time(23, 50, 0)
# ====================== НАСТРОЙКИ ФИЛЬТРАЦИИ ПО ТРЕНДУ ======================
ENABLE_TREND_FILTERING = True
TREND_CHECK_INTERVAL_SECONDS = 3600
TREND_THRESHOLD_PERCENT = Decimal('0.5')
