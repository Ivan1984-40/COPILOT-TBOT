from config import API_TOKEN, TICKER
from utils.logger import get_logger
from tinkoff.invest import Client

class MarketDataStream:
    def __init__(self):
        self.logger = get_logger("MarketDataStream")
        self.connected = False
        self.figi = None

    def get_figi(self, ticker):
        with Client(API_TOKEN) as client:
            shares = client.instruments.shares()
            for instrument in shares.instruments:
                if instrument.ticker == ticker:
                    self.figi = instrument.figi
                    return self.figi
            self.logger.error(f"FIGI для тикера {ticker} не найден.")
            return None

    def get_last_price(self, ticker):
        figi = self.get_figi(ticker)
        if not figi:
            self.logger.error(f"Не удалось получить FIGI для тикера {ticker}.")
            return None
        with Client(API_TOKEN) as client:
            try:
                # Получаем объект последней цены
                response = client.market_data.get_last_prices(figi=[figi])
                # response.last_prices — массив объектов LastPrice
                if response.last_prices:
                    price_obj = response.last_prices[0]
                    price = price_obj.price
                    # price.units и price.nano — компоненты цены
                    price_val = float(f"{price.units}.{abs(price.nano):09d}")
                    self.logger.info(f"Текущая цена {ticker}: {price_val}")
                    return price_val
                else:
                    self.logger.error(f"Нет данных last_prices для FIGI {figi}.")
                    return None
            except Exception as e:
                self.logger.error(f"Ошибка получения цены для {ticker}: {e}")
                return None

    def connect(self):
        self.connected = True
        self.logger.info("Подключение к REST-методам рынка.")

    def disconnect(self):
        self.connected = False
        self.logger.info("Отключение от рынка.")