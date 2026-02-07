from engine.data.data_fetcher import fetch_market_data


def get_market_data_service(symbol: str, period: str):
    data = fetch_market_data(symbol, period)
    return data
