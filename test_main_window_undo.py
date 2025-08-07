#!/usr/bin/env python3
"""
测试主窗口的撤销功能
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
        ['Name', 'Age', 'City'],
        ['Alice', '25', 'New York'],
        ['Bob', '30', 'London'],
        ['Charlie', '35', 'Tokyo']
    ]
    
    # 创建临时CSV文件
    temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8')
    writer = csv.writer(temp_file)
    writer.writerows(csv_content)
    temp_file.close()
    
    return temp_file.name


def test_main_window_undo():
    """测试主窗口的撤销功能"""
    print("开始测试主窗口撤销功能...")
    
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
    
    # 测试单元格编辑撤销
    print("\n=== 测试单元格编辑撤销 ===")
    old_value = window._data_manager.get_cell_data(1, 0)
    new_value = "Updated Alice"
    window._data_manager.set_cell_data(1, 0, new_value)
    print(f"修改单元格 [1, 0]: '{old_value}' -> '{new_value}'")
    
    # 撤销单元格编辑
    if window._undo_manager.can_undo():
        print(f"撤销操作: {window._undo_manager.get_undo_description()}")
        result = window._undo_manager.undo()
        print(f"撤销结果: {result}")
        restored_value = window._data_manager.get_cell_data(1, 0)
        print(f"恢复后的值: '{restored_value}'")
    
    # 测试添加行撤销
    print("\n=== 测试添加行撤销 ===")
    data, headers = window._data_manager.get_data()
    empty_row = [""] * len(headers)
    window._data_manager.add_row(empty_row)
    print(f"添加行后行数: {window._data_manager.get_row_count()}")
    
    # 撤销添加行
    if window._undo_manager.can_undo():
        print(f"撤销操作: {window._undo_manager.get_undo_description()}")
        result = window._undo_manager.undo()
        print(f"撤销结果: {result}")
        print(f"撤销后行数: {window._data_manager.get_row_count()}")
    
    # 测试删除行撤销
    print("\n=== 测试删除行撤销 ===")
    row_data = window._data_manager._data[1].copy()
    window._data_manager.remove_row(1)
    print(f"删除行后行数: {window._data_manager.get_row_count()}")
    
    # 撤销删除行
    if window._undo_manager.can_undo():
        print(f"撤销操作: {window._undo_manager.get_undo_description()}")
        result = window._undo_manager.undo()
        print(f"撤销结果: {result}")
        print(f"撤销后行数: {window._data_manager.get_row_count()}")
        restored_row_data = window._data_manager._data[1]
        print(f"恢复的行数据: {restored_row_data}")
    
    # 测试添加列撤销
    print("\n=== 测试添加列撤销 ===")
    window._data_manager.add_column("New Column")
    print(f"添加列后列数: {window._data_manager.get_column_count()}")
    
    # 撤销添加列
    if window._undo_manager.can_undo():
        print(f"撤销操作: {window._undo_manager.get_undo_description()}")
        result = window._undo_manager.undo()
        print(f"撤销结果: {result}")
        print(f"撤销后列数: {window._data_manager.get_column_count()}")
    
    # 清理临时文件
    os.unlink(csv_file)
    
    print("\n主窗口撤销功能测试完成！")


if __name__ == "__main__":
    test_main_window_undo()
