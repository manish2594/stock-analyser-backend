from app.core.exceptions import StockNotFoundException

STOCK_DATABASE = {
    "TCS": {
        "company_name": "Tata Consultancy Services",
        "exchange": "NSE"
    },
    "INFY": {
        "company_name": "Infosys Limited",
        "exchange": "NSE"
    },
    "RELIANCE": {
        "company_name": "Reliance Industries",
        "exchange": "NSE"
    },
    "MEESHO": {
        "company_name": "Meesho Ltd",
        "exchange": "BSE"
    }
}


def analyze_stock(symbol: str, analysis_type: str):

    stock = STOCK_DATABASE.get(symbol.upper())

    if not stock:
        raise StockNotFoundException(symbol)

    return {
        "symbol": symbol.upper(),
        "company_name": stock["company_name"],
        "exchange": stock["exchange"],
        "analysis_type": analysis_type,
        "status": "Analysis request received"
    }

def get_compny(symbol:str):

    stock = STOCK_DATABASE.get(symbol.upper())
    print('Stock_test',stock)
    if not stock:
        raise StockNotFoundException(symbol)

    return {
        "symbol": symbol,
        "company_name": stock["company_name"]
    }


def get_all_exchange(exchange:str):
     
    result = []
    for [symbol,value] in STOCK_DATABASE.items():
        if value["exchange"].upper() == exchange.upper() :
            result.append(value)

    
    print('result_test',result)

    return {
        "exchange": exchange,
        "all_stocks": result
    }