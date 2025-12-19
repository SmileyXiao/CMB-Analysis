"""
股票配置文件
用于配置需要分析的股票数据源和参数
"""

# 默认股票配置
DEFAULT_STOCKS = {
    # A股示例
    '600036': {
        'name': '招商银行',
        'market': 'A股',
        'source': 'akshare'
    },
    '000001': {
        'name': '平安银行',
        'market': 'A股', 
        'source': 'akshare'
    },
    '000002': {
        'name': '万科A',
        'market': 'A股',
        'source': 'akshare'
    }
}

# 数据源配置
DATA_SOURCES = {
    'akshare': {
        'module': 'akshare',
        'function': 'stock_zh_a_hist',
        'params': {
            'period': 'daily',
            'adjust': 'qfq'
        }
    },
    'yfinance': {
        'module': 'yfinance',
        'function': 'download',
        'params': {
            'period': '1d'
        }
    }
}

# 数据文件路径配置
DATA_PATHS = {
    'raw_data': '../data/raw/',
    'processed_data': '../data/processed/',
    'output': '../output/'
}
