import akshare as ak
import pandas as pd
from config.settings import SYMBOL, START_DATE, END_DATE

def fetch_stock_data():
    """获取股票历史数据"""
    df = ak.stock_zh_a_hist(symbol=SYMBOL, period="daily", 
                           start_date=START_DATE, end_date=END_DATE, adjust="qfq")
    df['日期'] = pd.to_datetime(df['日期'])
    df.set_index('日期', inplace=True)
    return df.sort_index()

# 测试这个模块
if __name__ == "__main__":
    data = fetch_stock_data()
    print(data.head())