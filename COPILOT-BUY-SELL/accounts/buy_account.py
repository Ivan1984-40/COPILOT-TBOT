
from config import BUY_ACCOUNT_ID, BUY_ACCOUNT_NAME_FOR_LOG, LOTS

class BuyAccountManager:
    def __init__(self):
        self.account_id = BUY_ACCOUNT_ID
        self.account_name = BUY_ACCOUNT_NAME_FOR_LOG
        self.lots = LOTS
        # Здесь будут методы и состояния для работы с BUY аккаунтом

    def sync_position(self):
        # Заглушка для синхронизации позиции
        pass