import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import sys
import os

# 添加config路径到系统路径
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'config'))
from stock_config import DEFAULT_STOCKS, DATA_SOURCES, DATA_PATHS
from time_config import DEFAULT_TIME_PERIODS, WAVETREND_PARAMS, PLOT_CONFIG, OUTPUT_CONFIG, SIGNAL_FILTER_CONFIG

class WaveTrendAnalyzer:
    """
    WaveTrend技术分析器
    支持多种股票数据源和时间周期配置
    """
    
    def __init__(self, stock_symbol=None, time_period='daily', params_type='default'):
        """
        初始化分析器
        
        参数:
        stock_symbol: str, 股票代码
        time_period: str, 时间周期 ('daily', 'weekly', 'monthly')
        params_type: str, 参数类型 ('default', 'sensitive', 'stable')
        """
        self.stock_symbol = stock_symbol
        self.time_period = time_period
        self.params = WAVETREND_PARAMS[params_type]
        self.time_config = DEFAULT_TIME_PERIODS[time_period]
        
    def fetch_data(self, stock_symbol=None, start_date=None, end_date=None):
        """
        获取股票数据
        
        参数:
        stock_symbol: str, 股票代码
        start_date: str, 开始日期 (格式: YYYYMMDD)
        end_date: str, 结束日期 (格式: YYYYMMDD)
        
        返回:
        DataFrame: 包含OHLC数据的DataFrame
        """
        symbol = stock_symbol or self.stock_symbol
        if not symbol:
            raise ValueError("请提供股票代码")
            
        if symbol not in DEFAULT_STOCKS:
            raise ValueError(f"不支持的股票代码: {symbol}")
            
        stock_info = DEFAULT_STOCKS[symbol]
        source_config = DATA_SOURCES[stock_info['source']]
        
        # 使用配置的默认日期
        start_date = start_date or self.time_config['start_date']
        end_date = end_date or self.time_config['end_date']
        
        try:
            if stock_info['source'] == 'akshare':
                import akshare as ak
                data = ak.stock_zh_a_hist(
                    symbol=symbol, 
                    period="daily",
                    start_date=start_date, 
                    end_date=end_date, 
                    adjust="qfq"
                )
                
                # 标准化列名
                data['Date'] = pd.to_datetime(data['日期'])
                data = data.rename(columns={
                    '开盘': 'Open', 
                    '最高': 'High', 
                    '最低': 'Low', 
                    '收盘': 'Close', 
                    '成交量': 'Volume'
                })
                
            elif stock_info['source'] == 'yfinance':
                import yfinance as yf
                ticker = yf.Ticker(symbol)
                data = ticker.history(start=start_date, end=end_date)
                data.reset_index(inplace=True)
                data['Date'] = pd.to_datetime(data['Date'])
                
            else:
                raise ValueError(f"不支持的数据源: {stock_info['source']}")
                
            return data[['Date', 'Open', 'High', 'Low', 'Close', 'Volume']]
            
        except ImportError as e:
            print(f"缺少依赖库: {e}")
            return self._create_sample_data()
        except Exception as e:
            print(f"获取数据失败: {e}")
            return self._create_sample_data()
    
    def _create_sample_data(self):
        """创建示例数据用于演示"""
        dates = pd.date_range(
            start=self.time_config['start_date'][:4] + '-' + 
                  self.time_config['start_date'][4:6] + '-' + 
                  self.time_config['start_date'][6:],
            end=self.time_config['end_date'][:4] + '-' + 
                self.time_config['end_date'][4:6] + '-' + 
                self.time_config['end_date'][6:],
            freq=self.time_config['freq']
        )
        
        np.random.seed(42)
        prices = 100 + np.cumsum(np.random.randn(len(dates)) * 0.5)
        
        return pd.DataFrame({
            'Date': dates,
            'Open': prices + np.random.randn(len(dates)) * 0.3,
            'High': prices + np.random.randn(len(dates)) * 0.5,
            'Low': prices - np.random.randn(len(dates)) * 0.5,
            'Close': prices,
            'Volume': np.random.randint(1000000, 10000000, len(dates))
        })
    
    def calculate_wavetrend(self, df):
        """
        计算WaveTrend with Crosses指标
        
        参数:
        df: DataFrame，包含['High', 'Low', 'Close']列的OHLC数据
        
        返回:
        DataFrame: 包含所有WaveTrend计算结果的原始数据，并新增计算出的指标列
        """
        # 获取参数
        n1 = self.params['n1']
        n2 = self.params['n2']
        obLevel1 = self.params['obLevel1']
        obLevel2 = self.params['obLevel2']
        osLevel1 = self.params['osLevel1']
        osLevel2 = self.params['osLevel2']
        
        # 确保数据按日期排序
        df = df.copy()
        if 'Date' in df.columns:
            df['Date'] = pd.to_datetime(df['Date'])
            df = df.sort_values('Date')
        
        # 1. 计算典型价格 (AP) - (高+低+收)/3
        df['ap'] = (df['High'] + df['Low'] + df['Close']) / 3
        
        # 2. 计算ESA (指数移动平均)
        df['esa'] = df['ap'].ewm(span=n1, adjust=False).mean()
        
        # 3. 计算D (绝对偏差的EMA)
        df['d'] = (df['ap'] - df['esa']).abs().ewm(span=n1, adjust=False).mean()
        
        # 4. 计算CI
        df['ci'] = (df['ap'] - df['esa']) / (0.015 * df['d'])
        
        # 5. 计算TCI (WaveTrend 1)
        df['wt1'] = df['ci'].ewm(span=n2, adjust=False).mean()
        
        # 6. 计算WaveTrend 2 (WT1的4周期简单移动平均)
        df['wt2'] = df['wt1'].rolling(window=4).mean()
        
        # 7. 计算WT1和WT2的差值（面积图）
        df['wt_diff'] = df['wt1'] - df['wt2']
        
        # 8. 检测交叉点（金叉/死叉）
        df['cross'] = 0
        df.loc[df['wt1'] > df['wt2'], 'cross'] = 1
        df.loc[df['wt1'] < df['wt2'], 'cross'] = -1
        
        # 生成交叉信号 (1为金叉，-1为死叉)
        df['cross_signal'] = ((df['cross'] == 1) & (df['cross'].shift(1) == -1)).astype(int) - \
                             ((df['cross'] == -1) & (df['cross'].shift(1) == 1)).astype(int)
        
        # 9. 标记超买超卖区域
        df['overbought_1'] = obLevel1
        df['overbought_2'] = obLevel2
        df['oversold_1'] = osLevel1
        df['oversold_2'] = osLevel2
        
        return df

    def filter_signals(self, df):
        """
        根据配置过滤交易信号，只保留接近超买超卖水平的信号

        参数:
        df: DataFrame, 包含WaveTrend指标和信号的数据

        返回:
        DataFrame: 过滤后的数据，信号列已更新
        """
        if not SIGNAL_FILTER_CONFIG['enable_filter']:
            return df

        df_filtered = df.copy()

        # 获取过滤阈值
        bullish_threshold = SIGNAL_FILTER_CONFIG['bullish_threshold']
        bearish_threshold = SIGNAL_FILTER_CONFIG['bearish_threshold']

        # 过滤金叉信号：只保留WT1/WT2值接近超买水平的信号
        bullish_mask = (df_filtered['cross_signal'] == 1) & \
                      ((df_filtered['wt1'] >= bullish_threshold) | (df_filtered['wt2'] >= bullish_threshold))
        bearish_mask = (df_filtered['cross_signal'] == -1) & \
                      ((df_filtered['wt1'] <= bearish_threshold) | (df_filtered['wt2'] <= bearish_threshold))

        # 创建过滤后的信号列
        df_filtered['cross_signal_filtered'] = 0
        df_filtered.loc[bullish_mask, 'cross_signal_filtered'] = 1
        df_filtered.loc[bearish_mask, 'cross_signal_filtered'] = -1

        # 同时保留原始信号列用于比较
        df_filtered['cross_signal_original'] = df_filtered['cross_signal']
        df_filtered['cross_signal'] = df_filtered['cross_signal_filtered']

        return df_filtered

    def plot_wavetrend(self, df, start_date=None, end_date=None, save_chart=False):
        """
        绘制WaveTrend指标图表
        
        参数:
        df: DataFrame, 包含WaveTrend指标的数据
        start_date: str, 开始日期
        end_date: str, 结束日期
        save_chart: bool, 是否保存图表
        """
        # 设置绘图样式
        plt.style.use(PLOT_CONFIG['style'])
        
        # 配置中文字体支持
        plt.rcParams['font.sans-serif'] = ['Arial Unicode MS', 'DejaVu Sans', 'sans-serif']
        plt.rcParams['axes.unicode_minus'] = False
        
        if start_date and end_date:
            plot_df = df[(df['Date'] >= start_date) & (df['Date'] <= end_date)]
        else:
            plot_df = df.tail(PLOT_CONFIG['default_points'])
        
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=PLOT_CONFIG['figure_size'])
        
        # 价格图表
        ax1.plot(plot_df['Date'], plot_df['Close'], label='Close Price', linewidth=2, color='blue')
        ax1.set_title(f'{self.stock_symbol} - {self.time_config["name"]}价格走势')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # WaveTrend图表
        colors = PLOT_CONFIG['colors']
        ax2.plot(plot_df['Date'], plot_df['wt1'], label='WT1 (WaveTrend)', 
                color=colors['wt1'], linewidth=2)
        ax2.plot(plot_df['Date'], plot_df['wt2'], label='WT2 (Signal)', 
                color=colors['wt2'], linewidth=2)
        
        # 绘制差值区域
        ax2.fill_between(plot_df['Date'], plot_df['wt_diff'], 0, 
                         where=(plot_df['wt_diff'] >= 0), 
                         color='lightgreen', alpha=0.5, label='WT1 > WT2')
        ax2.fill_between(plot_df['Date'], plot_df['wt_diff'], 0, 
                         where=(plot_df['wt_diff'] < 0), 
                         color='lightcoral', alpha=0.5, label='WT1 < WT2')
        
        # 绘制超买超卖水平线
        ax2.axhline(y=self.params['obLevel1'], color=colors['overbought'], 
                   linestyle='--', alpha=0.7, label=f'Over Bought 1 ({self.params["obLevel1"]})')
        ax2.axhline(y=self.params['obLevel2'], color=colors['overbought'], 
                   linestyle=':', alpha=0.7, label=f'Over Bought 2 ({self.params["obLevel2"]})')
        ax2.axhline(y=self.params['osLevel1'], color=colors['oversold'], 
                   linestyle='--', alpha=0.7, label=f'Over Sold 1 ({self.params["osLevel1"]})')
        ax2.axhline(y=self.params['osLevel2'], color=colors['oversold'], 
                   linestyle=':', alpha=0.7, label=f'Over Sold 2 ({self.params["osLevel2"]})')
        ax2.axhline(y=0, color='gray', linestyle='-', alpha=0.5)
        
        # 标记交叉点
        cross_up = plot_df[plot_df['cross_signal'] == 1]
        cross_down = plot_df[plot_df['cross_signal'] == -1]
        
        ax2.scatter(cross_up['Date'], cross_up['wt2'], 
                   color=colors['bullish_cross'], marker='^', s=100, label='Bullish Cross')
        ax2.scatter(cross_down['Date'], cross_down['wt2'], 
                   color=colors['bearish_cross'], marker='v', s=100, label='Bearish Cross')
        
        ax2.set_title(f'WaveTrend with Crosses Indicator - {self.params}')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        # 保存图表
        if save_chart or OUTPUT_CONFIG['save_charts']:
            output_dir = os.path.join(os.path.dirname(__file__), '..', 'output')
            os.makedirs(output_dir, exist_ok=True)
            filename = f"{self.stock_symbol}_{self.time_period}_wavetrend.{OUTPUT_CONFIG['chart_format']}"
            filepath = os.path.join(output_dir, filename)
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            print(f"图表已保存到: {filepath}")
        
        plt.show()
    
    def analyze(self, stock_symbol=None, start_date=None, end_date=None, save_results=False):
        """
        完整的分析流程
        
        参数:
        stock_symbol: str, 股票代码
        start_date: str, 开始日期
        end_date: str, 结束日期
        save_results: bool, 是否保存结果
        
        返回:
        DataFrame: 包含分析结果的DataFrame
        """
        # 获取数据
        data = self.fetch_data(stock_symbol, start_date, end_date)
        
        # 计算WaveTrend指标
        result_df = self.calculate_wavetrend(data)

        # 应用信号过滤
        result_df = self.filter_signals(result_df)

        # 显示结果
        print(f"\n=== {stock_symbol or self.stock_symbol} WaveTrend分析结果 ===")
        if SIGNAL_FILTER_CONFIG['enable_filter']:
            print(f"信号过滤已启用: {SIGNAL_FILTER_CONFIG['filter_description']}")
            print(f"金叉阈值: ≥{SIGNAL_FILTER_CONFIG['bullish_threshold']}, 死叉阈值: ≤{SIGNAL_FILTER_CONFIG['bearish_threshold']}")
        print(result_df[['Date', 'Close', 'wt1', 'wt2', 'cross_signal']].tail(20))

        # 生成交易信号总结
        signals = result_df[result_df['cross_signal'] != 0]
        original_signals = result_df[result_df['cross_signal_original'] != 0] if 'cross_signal_original' in result_df.columns else result_df[result_df['cross_signal'] != 0]

        print(f"\n原始信号: {len(original_signals)} 个, 过滤后信号: {len(signals)} 个")

        if len(signals) > 0:
            print("\n过滤后的交易信号:")
            for _, signal in signals.tail(10).iterrows():
                signal_type = "金叉买入" if signal['cross_signal'] == 1 else "死叉卖出"
                print(f"{signal['Date'].strftime('%Y-%m-%d')}: {signal_type} | "
                      f"WT1: {signal['wt1']:.2f}, WT2: {signal['wt2']:.2f}")
        else:
            print("\n没有符合过滤条件的交易信号")
        
        # 绘制图表
        self.plot_wavetrend(result_df, start_date, end_date)
        
        # 保存结果
        if save_results or OUTPUT_CONFIG['save_data']:
            output_dir = os.path.join(os.path.dirname(__file__), '..', 'output')
            os.makedirs(output_dir, exist_ok=True)
            filename = f"{stock_symbol or self.stock_symbol}_{self.time_period}_result.{OUTPUT_CONFIG['data_format']}"
            filepath = os.path.join(output_dir, filename)
            result_df.to_csv(filepath, index=False, encoding='utf-8-sig')
            print(f"分析结果已保存到: {filepath}")
        
        return result_df

# 便捷函数，保持与原版本的兼容性
def calculate_wavetrend(df, n1=10, n2=21, obLevel1=60, obLevel2=53, osLevel1=-60, osLevel2=-53):
    """
    兼容性函数 - 计算WaveTrend with Crosses指标
    """
    analyzer = WaveTrendAnalyzer()
    # 临时设置参数
    analyzer.params = {
        'n1': n1, 'n2': n2, 
        'obLevel1': obLevel1, 'obLevel2': obLevel2,
        'osLevel1': osLevel1, 'osLevel2': osLevel2
    }
    return analyzer.calculate_wavetrend(df)

def plot_wavetrend(df, start_date=None, end_date=None):
    """
    兼容性函数 - 绘制WaveTrend指标图表
    """
    analyzer = WaveTrendAnalyzer()
    analyzer.plot_wavetrend(df, start_date, end_date)
