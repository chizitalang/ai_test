#!/usr/bin/env python3
"""
主集成测试 - 测试完整的应用程序功能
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
        ['Name', 'Age', 'City', 'Email', 'Status'],
        ['Alice', '25', 'New York', 'alice@example.com', 'Active'],
        ['Bob', '30', 'London', 'bob@example.com', 'Inactive'],
        ['Charlie', '35', 'Tokyo', 'charlie@example.com', 'Active'],
        ['David', '40', 'Paris', 'david@example.com', 'Pending'],
        ['Eve', '45', 'Berlin', 'eve@example.com', 'Active']
    ]
    
    # 创建临时CSV文件
    temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8')
    writer = csv.writer(temp_file)
    writer.writerows(csv_content)
    temp_file.close()
    
    return temp_file.name


def test_main_integration():
    """主集成测试"""
    print("开始主集成测试...")
    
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
    
    # 测试基本功能
    print("\n=== 测试基本功能 ===")
    
    # 修改单元格
    print("修改单元格 [1, 0]...")
    window._data_manager.set_cell_data(1, 0, "Alice Smith")
    print(f"修改后值 [1, 0]: '{window._data_manager.get_cell_data(1, 0)}'")
    
    # 添加行
    print("\n添加行...")
    data, headers = window._data_manager.get_data()
    empty_row = [""] * len(headers)
    window._data_manager.add_row(empty_row)
    print(f"添加行后行数: {window._data_manager.get_row_count()}")
    
    # 添加列
    print("\n添加列...")
    window._data_manager.add_column("Phone")
    print(f"添加列后列数: {window._data_manager.get_column_count()}")
    
    # 测试撤销功能
    print("\n=== 测试撤销功能 ===")
    print(f"撤销可用: {window._undo_manager.can_undo()}")
    
    # 逐步撤销所有操作
    while window._undo_manager.can_undo():
        undo_desc = window._undo_manager.get_undo_description()
        print(f"撤销: {undo_desc}")
        result = window._undo_manager.undo()
        print(f"撤销结果: {result}")
    
    print(f"最终行数: {window._data_manager.get_row_count()}, 列数: {window._data_manager.get_column_count()}")
    
    # 清理临时文件
    os.unlink(csv_file)
    
    print("\n主集成测试完成！")


if __name__ == "__main__":
    test_main_integration()
