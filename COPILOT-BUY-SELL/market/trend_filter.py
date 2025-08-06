from config import ENABLE_TREND_FILTERING, TREND_CHECK_INTERVAL_SECONDS, TREND_THRESHOLD_PERCENT
from utils.logger import get_logger
from decimal import Decimal
import time

class TrendFilter:
    def __init__(self):
        self.logger = get_logger("TrendFilter")
        self.enabled = ENABLE_TREND_FILTERING
        self.last_trend_check_time = time.time()
        self.last_trend_check_price = None
        self.current_trend = None

    def check_trend(self, current_price):
        """Проверяет тренд, если прошло достаточно времени."""
        now = time.time()
        if not self.enabled:
            self.logger.info("Фильтрация по тренду отключена.")
            return None

        if self.last_trend_check_price is None:
            self.last_trend_check_price = Decimal(str(current_price))
            self.last_trend_check_time = now
            self.logger.info(f"Установлена начальная цена для тренда: {self.last_trend_check_price}")
            return None

        if now - self.last_trend_check_time < TREND_CHECK_INTERVAL_SECONDS:
            # Не пора проверять тренд
            return self.current_trend

        price_delta = Decimal(str(current_price)) - self.last_trend_check_price
        percent_change = (price_delta / self.last_trend_check_price * Decimal('100')) if self.last_trend_check_price else Decimal('0')
        trend = None

        if abs(percent_change) >= TREND_THRESHOLD_PERCENT:
            trend = "UP" if percent_change > 0 else "DOWN"
        else:
            trend = "SIDEWAYS"

        self.logger.info(f"Проверка тренда: цена изменилась на {percent_change:.2f}%. Тренд: {trend}")
        self.last_trend_check_price = Decimal(str(current_price))
        self.last_trend_check_time = now
        self.current_trend = trend
        return trend
