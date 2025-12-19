"""
WaveTrend源代码包
包含WaveTrend分析器和相关工具
"""

from .wavetrend_analyzer import WaveTrendAnalyzer, calculate_wavetrend, plot_wavetrend

__all__ = [
    'WaveTrendAnalyzer',
    'calculate_wavetrend',
    'plot_wavetrend'
]
