import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 获取当前文件的绝对路径（即 /src/main.py 的路径）
current_file_path = os.path.abspath(__file__)
# 获取src目录的路径
src_dir = os.path.dirname(current_file_path)
# 获取项目根目录（cmb_analysis）的路径
project_root = os.path.dirname(src_dir)
# 将项目根目录添加到Python路径的开头
sys.path.insert(0, project_root)

# 现在再导入您的自定义模块
from data_fetcher import fetch_stock_data
# ... 其他导入和代码保持不变

# 导入自定义模块
from data_fetcher import fetch_stock_data
from technical_analyzer import calculate_technicals
# from model_predictor import train_and_predict  # 可以后续引入AI模型

def main():
    # 1. 获取数据
    print("正在获取数据...")
    stock_data = fetch_stock_data()
    
    # 2. 技术分析
    print("正在计算技术指标...")
    analyzed_data = calculate_technicals(stock_data)
    
    # 3. (可选) AI模型预测
    # print("正在训练模型...")
    # predictions = train_and_predict(analyzed_data)
    
    # 4. 展示结果或进行回测
    # 默认的 .tail() 只会显示最后 5 条记录，导致你只看到 5 行。
    # 先显示数据总行数，再显示更多的尾部行以方便检查。
    print(f"总行数: {analyzed_data.shape[0]}")
    print(analyzed_data[['收盘', 'MA5', 'MA20']].tail(30))
    # ... 绘图代码也可以放在这里或单独的模块

if __name__ == "__main__":
    main()