#!/usr/bin/env python3
"""
测试WaveTrend项目结构的简单脚本
不依赖外部库，仅测试配置和导入
"""

import sys
import os

def test_project_structure():
    """测试项目结构"""
    print("WaveTrend项目结构测试")
    print("=" * 50)
    
    # 检查目录结构
    expected_dirs = [
        'config',
        'src', 
        'data',
        'data/raw',
        'data/processed',
        'output'
    ]
    
    print("检查目录结构:")
    for dir_path in expected_dirs:
        if os.path.exists(dir_path):
            print(f"✓ {dir_path}")
        else:
            print(f"✗ {dir_path}")
    
    # 检查文件存在性
    expected_files = [
        'config/stock_config.py',
        'config/time_config.py',
        'config/__init__.py',
        'src/wavetrend_analyzer.py',
        'src/__init__.py',
        'main.py',
        'requirements.txt',
        'README.md'
    ]
    
    print("\n检查文件:")
    for file_path in expected_files:
        if os.path.exists(file_path):
            print(f"✓ {file_path}")
        else:
            print(f"✗ {file_path}")
    
    # 测试配置导入（不导入pandas等外部库）
    print("\n测试配置导入:")
    try:
        # 添加config路径
        sys.path.insert(0, 'config')
        
        # 直接导入配置变量
        import importlib.util
        
        # 测试stock_config
        spec = importlib.util.spec_from_file_location("stock_config", "config/stock_config.py")
        stock_config = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(stock_config)
        
        print(f"✓ 股票配置加载成功，共{len(stock_config.DEFAULT_STOCKS)}只股票")
        
        # 测试time_config
        spec = importlib.util.spec_from_file_location("time_config", "config/time_config.py")
        time_config = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(time_config)
        
        print(f"✓ 时间配置加载成功，{len(time_config.DEFAULT_TIME_PERIODS)}种周期")
        print(f"✓ 参数配置加载成功，{len(time_config.WAVETREND_PARAMS)}种参数")
        
    except Exception as e:
        print(f"✗ 配置导入失败: {e}")
    
    print("\n测试完成!")

if __name__ == "__main__":
    test_project_structure()
