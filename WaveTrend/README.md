# WaveTrend技术分析项目

基于WaveTrend指标的技术分析工具，支持多种股票数据源和配置选项。

## 项目结构

```
WaveTrend/
├── config/                 # 配置文件目录
│   ├── stock_config.py     # 股票数据源配置
│   └── time_config.py      # 时间周期和参数配置
├── src/                    # 源代码目录
│   └── wavetrend_analyzer.py # WaveTrend分析器
├── data/                   # 数据目录
│   ├── raw/               # 原始数据
│   └── processed/         # 处理后的数据
├── output/                 # 输出目录
│   ├── charts/            # 图表文件
│   └── results/           # 分析结果
├── main.py                # 主程序入口
├── requirements.txt       # 依赖包列表
└── README.md             # 项目说明
```

## 功能特性

- 🔧 **灵活配置**: 通过配置文件轻松管理股票数据源和时间周期
- 📊 **多种数据源**: 支持AKShare（A股）和yfinance（美股）
- 🎯 **参数预设**: 提供默认、敏感、稳定三种参数配置
- 📈 **可视化分析**: 自动生成专业的技术分析图表
- 💾 **结果保存**: 支持保存分析结果和图表
- 🚀 **批量分析**: 支持一次性分析多只股票
- 🛠️ **命令行工具**: 提供丰富的命令行选项

## 安装依赖

```bash
pip install -r requirements.txt
```

## 使用方法

### 1. 查看可用配置

```bash
python main.py --list
```

### 2. 分析单只股票

```bash
# 基本用法
python main.py --symbol 600036

# 指定时间周期
python main.py --symbol 600036 --period weekly

# 使用不同参数
python main.py --symbol 600036 --params sensitive

# 指定日期范围
python main.py --symbol 600036 --start-date 20240101 --end-date 20241219

# 保存结果
python main.py --symbol 600036 --save
```

### 3. 批量分析

```bash
# 批量分析所有配置的股票
python main.py --batch

# 批量分析并保存结果
python main.py --batch --save
```

### 4. 编程方式使用

```python
from src.wavetrend_analyzer import WaveTrendAnalyzer

# 创建分析器
analyzer = WaveTrendAnalyzer(
    stock_symbol='600036',
    time_period='daily',
    params_type='default'
)

# 执行分析
result = analyzer.analyze(save_results=True)

# 仅获取数据
data = analyzer.fetch_data('600036', '20240101', '20241219')

# 仅计算指标
indicators = analyzer.calculate_wavetrend(data)

# 仅绘制图表
analyzer.plot_wavetrend(indicators)
```

## 配置说明

### 股票配置 (config/stock_config.py)

在 `DEFAULT_STOCKS` 字典中添加新的股票：

```python
DEFAULT_STOCKS = {
    '600036': {
        'name': '招商银行',
        'market': 'A股',
        'source': 'akshare'
    },
    'AAPL': {
        'name': 'Apple Inc.',
        'market': '美股',
        'source': 'yfinance'
    }
    # 添加更多股票...
}
```

### 时间配置 (config/time_config.py)

支持的时间周期：
- `daily`: 日线数据
- `weekly`: 周线数据  
- `monthly`: 月线数据

支持的参数类型：
- `default`: 默认参数
- `sensitive`: 敏感参数（反应更快）
- `stable`: 稳定参数（信号更可靠）

### 输出配置

分析结果会保存在 `output/` 目录下：
- 图表文件：`{股票代码}_{时间周期}_wavetrend.png`
- 数据文件：`{股票代码}_{时间周期}_result.csv`

## WaveTrend指标说明

WaveTrend是一个基于移动平均的动量振荡器，包含以下组件：

- **WT1**: 主要的WaveTrend线
- **WT2**: 信号线（WT1的4周期移动平均）
- **金叉**: WT1上穿WT2，买入信号
- **死叉**: WT1下穿WT2，卖出信号
- **超买区**: 指标高于53-60
- **超卖区**: 指标低于-53到-60

## 示例输出

```
=== 600036 WaveTrend分析结果 ===
          Date  Close        wt1        wt2  cross_signal
284 2024-12-16  30.25 -45.234567 -47.123456             0
285 2024-12-17  30.50 -43.456789 -46.234567             0
286 2024-12-18  30.75 -41.567890 -45.345678             0
287 2024-12-19  31.00 -39.678901 -44.456789             0

发现 5 个交易信号:
2024-11-15: 金叉买入 | WT1: -52.34, WT2: -54.23
2024-11-28: 死叉卖出 | WT1: 58.45, WT2: 56.34
```

## 注意事项

1. **数据源依赖**: 使用真实数据需要安装对应的数据源库（akshare或yfinance）
2. **网络连接**: 获取实时数据需要网络连接
3. **日期格式**: 日期格式为 YYYYMMDD，如 20241219
4. **权限问题**: 确保有写入output目录的权限

## 扩展开发

### 添加新的数据源

1. 在 `config/stock_config.py` 中添加数据源配置
2. 在 `src/wavetrend_analyzer.py` 的 `fetch_data` 方法中添加相应的数据处理逻辑

### 自定义指标

可以通过修改 `WAVETREND_PARAMS` 配置来调整指标参数，或直接修改 `calculate_wavetrend` 方法添加新的计算逻辑。

## 许可证

本项目采用MIT许可证，详见LICENSE文件。

## 贡献

欢迎提交Issue和Pull Request来改进这个项目！
