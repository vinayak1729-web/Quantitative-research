import yfinance as yf
def fetch_data(ticker,start_date,end_date):
    return yf.download(tickers=ticker,start=start_date,end=end_date,auto_adjust=False)

def Rsi(price,period=14):

    delta = price.diff()
    gain =(delta.where(delta>0,0)).rolling(window=period).mean()
    loss =(-delta.where(delta<0,0)).rolling(window=period).mean()    
    return (100-(100/(1+(gain/loss))))


def bb_bands(price,period=20,num_std=2):
    rolling_mean =price.rolling(window=period).mean()
    rolling_std =price.rolling(window=period).std()
    upper_band = rolling_mean+(rolling_std*num_std)
    lower_band = rolling_mean-(rolling_std*num_std)
    return upper_band,rolling_mean,lower_band


