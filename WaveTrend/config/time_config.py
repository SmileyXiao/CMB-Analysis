"""
时间配置文件
用于配置分析的时间周期和参数
"""

# 默认时间周期配置
DEFAULT_TIME_PERIODS = {
    'daily': {
        'name': '日线',
        'start_date': '20240101',
        'end_date': '20241219',
        'freq': 'D'
    },
    'weekly': {
        'name': '周线',
        'start_date': '20230101',
        'end_date': '20241219',
        'freq': 'W'
    },
    'monthly': {
        'name': '月线',
        'start_date': '20200101',
        'end_date': '20241219',
        'freq': 'M'
    }
}

# WaveTrend指标参数配置
WAVETREND_PARAMS = {
    'default': {
        'n1': 10,           # 通道长度
        'n2': 21,           # 平均长度
        'obLevel1': 60,     # 超买水平1
        'obLevel2': 53,     # 超买水平2
        'osLevel1': -60,    # 超卖水平1
        'osLevel2': -53     # 超卖水平2
    },
    'sensitive': {
        'n1': 8,
        'n2': 16,
        'obLevel1': 55,
        'obLevel2': 48,
        'osLevel1': -55,
        'osLevel2': -48
    },
    'stable': {
        'n1': 12,
        'n2': 26,
        'obLevel1': 65,
        'obLevel2': 58,
        'osLevel1': -65,
        'osLevel2': -58
    }
}

# 绘图配置
PLOT_CONFIG = {
    'default_points': 200,          # 默认显示的数据点数
    'figure_size': (15, 10),        # 图表大小
    'style': 'seaborn-v0_8',        # 图表样式
    'colors': {
        'wt1': 'green',
        'wt2': 'red',
        'bullish_cross': 'blue',
        'bearish_cross': 'black',
        'overbought': 'red',
        'oversold': 'green'
    }
}

# 输出配置
OUTPUT_CONFIG = {
    'save_charts': True,            # 是否保存图表
    'chart_format': 'png',           # 图表格式
    'save_data': True,              # 是否保存计算结果
    'data_format': 'csv',            # 数据格式
    'output_dir': '../output/'       # 输出目录
}

# 信号过滤配置
SIGNAL_FILTER_CONFIG = {
    'enable_filter': True,          # 是否启用信号过滤
    'bullish_threshold': 45,        # 金叉信号的WT1/WT2接近超买水平的阈值
    'bearish_threshold': -45,       # 死叉信号的WT1/WT2接近超卖水平的阈值
    'filter_description': '只显示接近超买超卖水平的信号'
}
