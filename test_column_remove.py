#!/usr/bin/env python3
"""
测试列删除功能
"""

import sys
import os
import tempfile
import csv

# 添加src目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.frontend.main_window import MainWindow
from PySide6.QtWidgets import QApplication
from src.backend.data_manager import DataManager
from src.backend.undo_manager import UndoManager, OperationType


def create_test_csv():
    """创建测试CSV文件"""
    csv_content = [
        ['Name', 'Age', 'City', 'Email', 'Phone'],
        ['Alice', '25', 'New York', 'alice@example.com', '123-456-7890'],
        ['Bob', '30', 'London', 'bob@example.com', '098-765-4321'],
        ['Charlie', '35', 'Tokyo', 'charlie@example.com', '555-123-4567']
    ]
    
    # 创建临时CSV文件
    temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8')
    writer = csv.writer(temp_file)
    writer.writerows(csv_content)
    temp_file.close()
    
    return temp_file.name


def test_column_remove():
    """测试列删除功能"""
    print("开始测试列删除功能...")
    
    # 创建应用程序实例
    app = QApplication.instance()
    if app is None:
        app = QApplication(sys.argv)
    
    # 创建主窗口
    window = MainWindow()
    
    # 加载测试数据
    csv_file = create_test_csv()
    window._data_manager.load_csv_data(csv_file)
    window._fixed_model.refresh_data()
    window._scroll_model.refresh_data()
    
    print(f"初始状态 - 行数: {window._data_manager.get_row_count()}, 列数: {window._data_manager.get_column_count()}")
    print(f"初始表头: {window._data_manager.get_headers()}")
    
    # 显示初始数据
    print("\n初始数据:")
    data, headers = window._data_manager.get_data()
    for i, row in enumerate(data):
        print(f"  行 {i}: {row}")
    
    # 测试删除列功能
    print("\n=== 测试删除列功能 ===")
    
    # 删除第2列 (Age)
    print("删除第2列 (Age)...")
    result = window._data_manager.remove_column(1)
    print(f"删除结果: {result}")
    print(f"删除后列数: {window._data_manager.get_column_count()}")
    print(f"删除后表头: {window._data_manager.get_headers()}")
    
    # 显示删除后的数据
    print("\n删除列后的数据:")
    data, headers = window._data_manager.get_data()
    for i, row in enumerate(data):
        print(f"  行 {i}: {row}")
    
    # 测试撤销删除列
    print("\n=== 测试撤销删除列 ===")
    if window._undo_manager.can_undo():
        undo_desc = window._undo_manager.get_undo_description()
        print(f"撤销操作: {undo_desc}")
        result = window._undo_manager.undo()
        print(f"撤销结果: {result}")
        print(f"撤销后列数: {window._data_manager.get_column_count()}")
        print(f"撤销后表头: {window._data_manager.get_headers()}")
        
        # 显示撤销后的数据
        print("\n撤销后的数据:")
        data, headers = window._data_manager.get_data()
        for i, row in enumerate(data):
            print(f"  行 {i}: {row}")
    
    # 测试重做删除列
    print("\n=== 测试重做删除列 ===")
    if window._undo_manager.can_redo():
        redo_desc = window._undo_manager.get_redo_description()
        print(f"重做操作: {redo_desc}")
        result = window._undo_manager.redo()
        print(f"重做结果: {result}")
        print(f"重做后列数: {window._data_manager.get_column_count()}")
        print(f"重做后表头: {window._data_manager.get_headers()}")
        
        # 显示重做后的数据
        print("\n重做后的数据:")
        data, headers = window._data_manager.get_data()
        for i, row in enumerate(data):
            print(f"  行 {i}: {row}")
    
    # 清理临时文件
    os.unlink(csv_file)
    
    print("\n列删除功能测试完成！")


if __name__ == "__main__":
    test_column_remove()
