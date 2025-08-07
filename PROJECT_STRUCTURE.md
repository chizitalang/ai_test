# Qtable 项目结构说明

## 项目概述
Qtable 是一个基于 PySide6 的数据表格编辑器，支持数据修改记录、撤销/重做功能、列标识设置等特性。

## 核心文件结构

```
Qtable/
├── src/                    # 核心源代码目录
│   ├── backend/           # 后端组件
│   │   ├── data_manager.py    # 数据管理器
│   │   ├── undo_manager.py    # 撤销管理器
│   │   └── __init__.py
│   ├── frontend/          # 前端组件
│   │   ├── main_window.py     # 主窗口
│   │   ├── table_model.py     # 表格模型
│   │   ├── table_view.py      # 表格视图
│   │   ├── dict_tree_model.py # 树形视图模型
│   │   ├── change_history_dialog.py  # 变更历史对话框
│   │   ├── record_dialog.py   # 记录对话框
│   │   ├── insert_row_dialog.py     # 插入行对话框
│   │   ├── insert_column_dialog.py  # 插入列对话框
│   │   ├── column_marker_dialog.py  # 列标识对话框
│   │   ├── column_reorder_dialog.py # 列重排序对话框
│   │   ├── batch_insert_dialog.py   # 批量插入对话框
│   │   └── __init__.py
│   ├── event_bus.py        # 事件总线
│   ├── event_handlers.py   # 事件处理器
│   ├── events.py           # 事件定义
│   ├── csv_loader.py       # CSV加载器
│   └── __init__.py
├── main_new.py            # 主程序入口
├── config.ini             # 配置文件
├── table.csv              # 示例数据文件
├── large_data.csv         # 大数据测试文件
├── pyproject.toml         # 项目配置
├── poetry.lock            # 依赖锁定文件
├── README.md              # 项目说明
├── USER_MANUAL.md         # 用户手册
├── DESIGN_DOCUMENT.md     # 设计文档
├── test_main_integration.py     # 主集成测试
├── test_main_window_undo.py     # 主窗口撤销功能测试
├── test_undo_redo_fixed.py      # 修复后的撤销/重做功能测试
└── test_column_remove.py        # 列删除功能测试
```

## 核心组件说明

### 1. 数据管理层 (src/backend/)
- **data_manager.py**: 负责数据的核心操作和修改记录
- **undo_manager.py**: 实现撤销/重做功能

### 2. 界面层 (src/frontend/)
- **main_window.py**: 主窗口界面，整合前后端
- **table_model.py**: 表格数据模型
- **table_view.py**: 表格视图组件
- **dict_tree_model.py**: 树形视图数据模型

### 3. 对话框组件
- **change_history_dialog.py**: 显示数据变更历史
- **record_dialog.py**: 显示修改记录
- **insert_row_dialog.py**: 插入行对话框
- **insert_column_dialog.py**: 插入列对话框
- **column_marker_dialog.py**: 列标识设置对话框

### 4. 事件系统
- **event_bus.py**: 事件总线，实现组件间解耦通信
- **event_handlers.py**: 事件处理器
- **events.py**: 事件定义

## 主要功能

1. **数据编辑**: 支持单元格编辑、行/列操作
2. **撤销/重做**: 完整的撤销/重做功能，支持多种操作类型
3. **数据导入/导出**: CSV文件的加载和保存
4. **列标识**: 可设置列标识，用于冻结列显示
5. **变更记录**: 详细记录所有数据变更历史
6. **树形视图**: 支持以树形结构显示字典数据

## 测试文件

保留的核心测试文件：
- **test_main_integration.py**: 主集成测试
- **test_main_window_undo.py**: 主窗口撤销功能测试
- **test_undo_redo_fixed.py**: 修复后的撤销/重做功能测试
- **test_column_remove.py**: 列删除功能测试

## 运行项目

```bash
# 安装依赖
poetry install

# 运行主程序
poetry run python main_new.py

# 运行测试
poetry run python test_main_integration.py
poetry run python test_main_window_undo.py
poetry run python test_undo_redo_fixed.py
poetry run python test_column_remove.py
