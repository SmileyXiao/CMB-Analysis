#!/usr/bin/env python3
"""
WaveTrend项目演示脚本
展示配置功能和项目结构（不需要pandas等外部库）
"""

import sys
import os

def demo_config():
    """演示配置功能"""
    print("WaveTrend技术分析项目演示")
    print("=" * 50)
    
    # 导入配置
    sys.path.insert(0, 'config')
    import importlib.util
    
    # 加载股票配置
    spec = importlib.util.spec_from_file_location("stock_config", "config/stock_config.py")
    stock_config = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(stock_config)
    
    print("📈 可配置的股票:")
    for symbol, info in stock_config.DEFAULT_STOCKS.items():
        print(f"  {symbol}: {info['name']} ({info['market']}) - {info['source']}")
    
    # 加载时间配置
    spec = importlib.util.spec_from_file_location("time_config", "config/time_config.py")
    time_config = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(time_config)
    
    print("\n⏰ 可用时间周期:")
    for period, config in time_config.DEFAULT_TIME_PERIODS.items():
        print(f"  {period}: {config['name']} ({config['start_date']} ~ {config['end_date']})")
    
    print("\n⚙️ WaveTrend参数配置:")
    for param_type, params in time_config.WAVETREND_PARAMS.items():
        print(f"  {param_type}: n1={params['n1']}, n2={params['n2']}, "
              f"OB={params['obLevel1']}/{params['obLevel2']}, "
              f"OS={params['osLevel1']}/{params['osLevel2']}")
    
    print("\n🎨 绘图配置:")
    plot_config = time_config.PLOT_CONFIG
    print(f"  图表大小: {plot_config['figure_size']}")
    print(f"  默认显示点数: {plot_config['default_points']}")
    print(f"  样式: {plot_config['style']}")
    
    print("\n💾 输出配置:")
    output_config = time_config.OUTPUT_CONFIG
    print(f"  保存图表: {output_config['save_charts']}")
    print(f"  保存数据: {output_config['save_data']}")
    print(f"  图表格式: {output_config['chart_format']}")
    print(f"  数据格式: {output_config['data_format']}")

def demo_usage():
    """演示使用方法"""
    print("\n🚀 使用方法演示:")
    print("=" * 30)
    
    print("\n1. 查看配置:")
    print("   python main.py --list")
    
    print("\n2. 分析单只股票:")
    print("   python main.py --symbol 600036")
    print("   python main.py --symbol 600036 --period weekly --params sensitive")
    
    print("\n3. 批量分析:")
    print("   python main.py --batch --save")
    
    print("\n4. 自定义时间范围:")
    print("   python main.py --symbol 600036 --start-date 20240101 --end-date 20241219")
    
    print("\n5. 编程方式使用:")
    print("   from src.wavetrend_analyzer import WaveTrendAnalyzer")
    print("   analyzer = WaveTrendAnalyzer('600036', 'daily', 'default')")
    print("   result = analyzer.analyze()")

def demo_project_structure():
    """演示项目结构"""
    print("\n📁 项目结构:")
    print("=" * 30)
    
    structure = """
WaveTrend/
├── config/                 # 配置文件
│   ├── stock_config.py     # 股票数据源配置
│   ├── time_config.py      # 时间周期和参数配置
│   └── __init__.py         # 包初始化
├── src/                    # 源代码
│   ├── wavetrend_analyzer.py # WaveTrend分析器
│   └── __init__.py         # 包初始化
├── data/                   # 数据目录
│   ├── raw/               # 原始数据
│   └── processed/         # 处理后数据
├── output/                # 输出目录
├── main.py                # 主程序
├── requirements.txt       # 依赖包
├── README.md             # 项目文档
├── test_structure.py     # 结构测试
└── demo.py              # 演示脚本
    """
    print(structure)

if __name__ == "__main__":
    demo_config()
    demo_usage()
    demo_project_structure()
    
    print("\n✅ 项目已成功创建!")
    print("📝 请等待依赖安装完成后，即可使用完整功能。")
    print("🔧 安装命令: pip install -r requirements.txt")
