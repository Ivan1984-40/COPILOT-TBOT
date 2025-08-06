class Order:
    def __init__(self, order_id, ticker, lots, price, order_type, status="NEW"):
        self.order_id = order_id
        self.ticker = ticker
        self.lots = lots
        self.price = price
        self.order_type = order_type
        self.status = status
