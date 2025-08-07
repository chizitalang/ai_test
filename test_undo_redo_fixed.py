#!/usr/bin/env python3
"""
测试修复后的撤销/重做功能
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


def test_undo_redo_fixed():
    """测试修复后的撤销/重做功能"""
    print("开始测试修复后的撤销/重做功能...")
    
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
    
    # 执行一系列操作
    print("\n=== 执行一系列操作 ===")
    
    # 1. 修改单元格
    print("1. 修改单元格 [1, 0]...")
    window._data_manager.set_cell_data(1, 0, "Updated Alice")
    
    # 2. 添加行
    print("2. 添加行...")
    data, headers = window._data_manager.get_data()
    empty_row = [""] * len(headers)
    window._data_manager.add_row(empty_row)
    
    # 3. 删除行
    print("3. 删除行 2...")
    window._data_manager.remove_row(2)
    
    # 4. 添加列
    print("4. 添加列...")
    window._data_manager.add_column("Email")
    
    # 5. 修改新列的单元格
    print("5. 修改新列的单元格 [1, 3]...")
    window._data_manager.set_cell_data(1, 3, "alice@example.com")
    
    print(f"操作后状态 - 行数: {window._data_manager.get_row_count()}, 列数: {window._data_manager.get_column_count()}")
    print(f"撤销栈大小: {len(window._undo_manager._undo_stack)}")
    print(f"重做栈大小: {len(window._undo_manager._redo_stack)}")
    
    # 测试撤销功能
    print("\n=== 测试撤销功能 ===")
    while window._undo_manager.can_undo():
        undo_desc = window._undo_manager.get_undo_description()
        print(f"撤销: {undo_desc}")
        result = window._undo_manager.undo()
        print(f"  结果: {result}")
    
    print(f"撤销后状态 - 行数: {window._data_manager.get_row_count()}, 列数: {window._data_manager.get_column_count()}")
    print(f"撤销栈大小: {len(window._undo_manager._undo_stack)}")
    print(f"重做栈大小: {len(window._undo_manager._redo_stack)}")
    
    # 测试重做功能
    print("\n=== 测试重做功能 ===")
    while window._undo_manager.can_redo():
        redo_desc = window._undo_manager.get_redo_description()
        print(f"重做: {redo_desc}")
        result = window._undo_manager.redo()
        print(f"  结果: {result}")
    
    print(f"重做后状态 - 行数: {window._data_manager.get_row_count()}, 列数: {window._data_manager.get_column_count()}")
    print(f"撤销栈大小: {len(window._undo_manager._undo_stack)}")
    print(f"重做栈大小: {len(window._undo_manager._redo_stack)}")
    
    # 再次测试撤销功能
    print("\n=== 再次测试撤销功能 ===")
    while window._undo_manager.can_undo():
        undo_desc = window._undo_manager.get_undo_description()
        print(f"撤销: {undo_desc}")
        result = window._undo_manager.undo()
        print(f"  结果: {result}")
    
    print(f"最终状态 - 行数: {window._data_manager.get_row_count()}, 列数: {window._data_manager.get_column_count()}")
    
    # 清理临时文件
    os.unlink(csv_file)
    
    print("\n修复后的撤销/重做功能测试完成！")


if __name__ == "__main__":
    test_undo_redo_fixed()
