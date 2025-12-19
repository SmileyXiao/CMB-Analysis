"""
WaveTrend配置包
包含股票数据源和时间周期配置
"""

from .stock_config import DEFAULT_STOCKS, DATA_SOURCES, DATA_PATHS
from .time_config import DEFAULT_TIME_PERIODS, WAVETREND_PARAMS, PLOT_CONFIG, OUTPUT_CONFIG

__all__ = [
    'DEFAULT_STOCKS',
    'DATA_SOURCES', 
    'DATA_PATHS',
    'DEFAULT_TIME_PERIODS',
    'WAVETREND_PARAMS',
    'PLOT_CONFIG',
    'OUTPUT_CONFIG'
]
