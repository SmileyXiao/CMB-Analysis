#!/usr/bin/env python3
"""
WaveTrend技术分析主程序
支持多种配置选项和批量分析
"""

import sys
import os
import argparse
from datetime import datetime

# 添加src路径到系统路径
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from wavetrend_analyzer import WaveTrendAnalyzer
from config.stock_config import DEFAULT_STOCKS
from config.time_config import DEFAULT_TIME_PERIODS, WAVETREND_PARAMS

def parse_arguments():
    """解析命令行参数"""
    parser = argparse.ArgumentParser(description='WaveTrend技术分析工具')
    
    parser.add_argument('--symbol', '-s', type=str, 
                       help='股票代码 (例如: 600036)')
    parser.add_argument('--period', '-p', type=str, default='daily',
                       choices=['daily', 'weekly', 'monthly'],
                       help='时间周期 (默认: daily)')
    parser.add_argument('--params', type=str, default='default',
                       choices=['default', 'sensitive', 'stable'],
                       help='WaveTrend参数类型 (默认: default)')
    parser.add_argument('--start-date', type=str, 
                       help='开始日期 (格式: YYYYMMDD)')
    parser.add_argument('--end-date', type=str, 
                       help='结束日期 (格式: YYYYMMDD)')
    parser.add_argument('--save', action='store_true',
                       help='保存分析结果和图表')
    parser.add_argument('--batch', action='store_true',
                       help='批量分析所有配置的股票')
    parser.add_argument('--list', action='store_true',
                       help='显示可用的股票和配置')
    
    return parser.parse_args()

def list_available_configs():
    """显示可用的配置信息"""
    print("=== 可用股票配置 ===")
    for symbol, info in DEFAULT_STOCKS.items():
        print(f"{symbol}: {info['name']} ({info['market']}) - 数据源: {info['source']}")
    
    print("\n=== 可用时间周期 ===")
    for period, config in DEFAULT_TIME_PERIODS.items():
        print(f"{period}: {config['name']} ({config['start_date']} ~ {config['end_date']})")
    
    print("\n=== 可用参数配置 ===")
    for param_type, params in WAVETREND_PARAMS.items():
        print(f"{param_type}: {params}")

def analyze_single_stock(args):
    """分析单个股票"""
    symbol = args.symbol
    if not symbol:
        print("错误: 请提供股票代码或使用 --batch 进行批量分析")
        return
    
    print(f"开始分析股票: {symbol}")
    print(f"时间周期: {args.period}")
    print(f"参数类型: {args.params}")
    
    # 创建分析器
    analyzer = WaveTrendAnalyzer(
        stock_symbol=symbol,
        time_period=args.period,
        params_type=args.params
    )
    
    # 执行分析
    try:
        result_df = analyzer.analyze(
            stock_symbol=symbol,
            start_date=args.start_date,
            end_date=args.end_date,
            save_results=args.save
        )
        
        if result_df is not None:
            print("\n分析完成!")
            print(f"数据点数: {len(result_df)}")
            
            # 统计信号
            signals = result_df[result_df['cross_signal'] != 0]
            bullish_signals = signals[signals['cross_signal'] == 1]
            bearish_signals = signals[signals['cross_signal'] == -1]
            
            print(f"金叉信号: {len(bullish_signals)} 个")
            print(f"死叉信号: {len(bearish_signals)} 个")
            
    except Exception as e:
        print(f"分析失败: {e}")

def analyze_batch_stocks(args):
    """批量分析股票"""
    print("开始批量分析...")
    print(f"股票数量: {len(DEFAULT_STOCKS)}")
    print(f"时间周期: {args.period}")
    print(f"参数类型: {args.params}")
    
    results = {}
    
    for symbol in DEFAULT_STOCKS.keys():
        print(f"\n{'='*50}")
        print(f"分析股票: {symbol}")
        print(f"{'='*50}")
        
        try:
            # 创建分析器
            analyzer = WaveTrendAnalyzer(
                stock_symbol=symbol,
                time_period=args.period,
                params_type=args.params
            )
            
            # 执行分析
            result_df = analyzer.analyze(
                stock_symbol=symbol,
                start_date=args.start_date,
                end_date=args.end_date,
                save_results=args.save
            )

            if result_df is not None:
                # 统计信号
                signals = result_df[result_df['cross_signal'] != 0]
                original_signals = result_df[result_df['cross_signal_original'] != 0] if 'cross_signal_original' in result_df.columns else signals
                bullish_signals = signals[signals['cross_signal'] == 1]
                bearish_signals = signals[signals['cross_signal'] == -1]

                results[symbol] = {
                    'total_signals': len(signals),
                    'original_signals': len(original_signals),
                    'bullish_signals': len(bullish_signals),
                    'bearish_signals': len(bearish_signals),
                    'data_points': len(result_df),
                    'latest_wt1': result_df['wt1'].iloc[-1],
                    'latest_wt2': result_df['wt2'].iloc[-1]
                }

                print(f"✓ 分析完成 - 原始信号: {len(original_signals)} 个, 过滤后: {len(signals)} 个")
            
        except Exception as e:
            print(f"✗ 分析失败: {e}")
            results[symbol] = {'error': str(e)}
    
    # 输出汇总报告
    print(f"\n{'='*60}")
    print("批量分析汇总报告")
    print(f"{'='*60}")
    
    total_original_signals = sum(result.get('original_signals', 0) for result in results.values() if 'error' not in result)
    total_filtered_signals = sum(result.get('total_signals', 0) for result in results.values() if 'error' not in result)
    
    print(f"总计原始信号: {total_original_signals} 个, 过滤后信号: {total_filtered_signals} 个 (过滤率: {(1 - total_filtered_signals/total_original_signals)*100:.1f}%)")
    print("-" * 60)
    
    for symbol, result in results.items():
        if 'error' in result:
            print(f"{symbol}: 分析失败 - {result['error']}")
        else:
            filter_rate = (1 - result['total_signals']/result['original_signals'])*100 if result['original_signals'] > 0 else 0
            print(f"{symbol}: 数据{result['data_points']}点 | "
                  f"原始{result['original_signals']}→过滤{result['total_signals']}个 | "
                  f"过滤率{filter_rate:.1f}% | "
                  f"金叉{result['bullish_signals']}个 | "
                  f"死叉{result['bearish_signals']}个 | "
                  f"最新WT1:{result['latest_wt1']:.2f} | "
                  f"最新WT2:{result['latest_wt2']:.2f}")

def main():
    """主函数"""
    print("WaveTrend技术分析工具")
    print("=" * 50)
    
    args = parse_arguments()
    
    # 显示配置信息
    if args.list:
        list_available_configs()
        return
    
    # 检查股票代码
    if not args.symbol and not args.batch:
        print("错误: 请提供股票代码 (--symbol) 或使用批量分析 (--batch)")
        print("使用 --list 查看可用配置")
        return
    
    # 执行分析
    if args.batch:
        analyze_batch_stocks(args)
    else:
        analyze_single_stock(args)
    
    print("\n分析完成!")

if __name__ == "__main__":
    main()
