class StockNotFoundException(Exception):

    def __init__(self, symbol: str):
        self.symbol = symbol
        self.message = f"Stock {symbol} not found"