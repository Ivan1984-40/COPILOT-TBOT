from config import SELL_ACCOUNT_ID, SELL_ACCOUNT_NAME_FOR_LOG, LOTS

class SellAccountManager:
    def __init__(self):
        self.account_id = SELL_ACCOUNT_ID
        self.account_name = SELL_ACCOUNT_NAME_FOR_LOG
        self.lots = LOTS
        # Здесь будут методы и состояния для работы с SELL аккаунтом

    def sync_position(self):
        # Заглушка для синхронизации позиции
        pass
