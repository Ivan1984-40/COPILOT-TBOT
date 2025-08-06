from decimal import Decimal

def convert_price_to_decimal(price):
    # Преобразование цены из формата API в Decimal
    return Decimal(str(price))
