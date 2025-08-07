# Qtable - 数据表格编辑器设计文档

## 1. 项目概述

### 1.1 项目简介
Qtable 是一个基于 PySide6 开发的高级数据表格编辑器，采用前后端分离架构设计。该程序提供了强大的 CSV 数据处理能力，支持大文件操作、实时修改跟踪、撤销重做、列冻结、拖拽排序等功能。

### 1.2 技术栈
- **GUI框架**: PySide6 (Qt for Python)
- **编程语言**: Python 3.11+
- **架构模式**: 前后端分离 (Frontend-Backend Separation)
- **数据格式**: CSV
- **日志系统**: Python logging
- **配置管理**: configparser

### 1.3 核心特性
- 📊 双视图表格显示（冻结列 + 滚动列）
- 🔄 实时数据修改跟踪和颜色标记
- ↩️ 完整的撤销/重做功能
- 🎯 列标识和冻结功能
- 📝 变更历史记录和日志
- 🚀 高性能大文件处理
- 🎨 现代化的用户界面

## 2. 系统架构设计

### 2.1 整体架构
```
┌─────────────────────────────────────────────────────────────┐
│                        Qtable 应用程序                        │
├─────────────────────────────────────────────────────────────┤
│  前端层 (Frontend Layer)                                    │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │ MainWindow  │  │ TableView   │  │ TableModel  │         │
│  │             │  │             │  │             │         │
│  │ 主窗口管理   │  │ 表格视图     │  │ 数据模型     │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
├─────────────────────────────────────────────────────────────┤
│  后端层 (Backend Layer)                                     │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │DataManager  │  │UndoManager  │  │   Logger    │         │
│  │             │  │             │  │             │         │
│  │ 数据管理     │  │ 撤销重做     │  │ 日志记录     │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
├─────────────────────────────────────────────────────────────┤
│  数据层 (Data Layer)                                        │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   CSV文件   │  │  配置文件   │  │  日志文件   │         │
│  │             │  │             │  │             │         │
│  │ 数据存储     │  │ 系统配置     │  │ 操作记录     │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
└─────────────────────────────────────────────────────────────┘
```

### 2.2 前后端分离设计

#### 2.2.1 设计原则
- **职责分离**: 前端负责UI展示和用户交互，后端负责数据处理和业务逻辑
- **松耦合**: 前后端通过明确的接口进行通信，降低模块间依赖
- **可扩展性**: 后端逻辑可以独立演进，前端可以灵活替换
- **可测试性**: 后端逻辑可以独立进行单元测试

#### 2.2.2 通信机制
- **信号槽机制**: 使用Qt的信号槽进行前后端通信
- **数据绑定**: 通过DataManager统一管理数据状态
- **事件驱动**: 基于事件驱动的响应式架构

### 2.3 核心模块设计

#### 2.3.1 后端模块 (Backend)

##### DataManager (数据管理器)
```python
class DataManager:
    """数据管理器 - 核心数据操作和状态管理"""
    
    主要职责:
    - CSV文件读写操作
    - 数据增删改查
    - 修改状态跟踪
    - 变更历史记录
    - 列排序和标记管理
    
    核心接口:
    - load_csv_data(file_path) -> bool
    - save_csv_data(file_path) -> bool
    - add_row(row_data) -> bool
    - insert_row(position, row_data) -> bool
    - remove_row(row) -> bool
    - set_cell_data(row, col, value) -> bool
    - get_modified_rows_summary() -> List[Dict]
```

##### UndoManager (撤销管理器)
```python
class UndoManager:
    """撤销管理器 - 操作历史管理和撤销重做"""
    
    主要职责:
    - 操作历史记录
    - 撤销/重做功能
    - 操作类型管理
    - 状态恢复
    
    核心接口:
    - add_operation(operation_type, data, description)
    - undo() -> bool
    - redo() -> bool
    - can_undo() -> bool
    - can_redo() -> bool
```

#### 2.3.2 前端模块 (Frontend)

##### MainWindow (主窗口)
```python
class MainWindow(QMainWindow):
    """主窗口 - 应用程序主界面和协调器"""
    
    主要职责:
    - 界面布局管理
    - 菜单和工具栏
    - 前后端协调
    - 用户操作处理
    - 状态同步管理
    
    核心功能:
    - 双视图表格显示
    - 列冻结和拖拽
    - 文件操作
    - 撤销重做
    - 变更历史查看
```

##### TableModel (表格模型)
```python
class TableModel(QAbstractTableModel):
    """表格模型 - Qt数据模型适配器"""
    
    主要职责:
    - Qt模型接口实现
    - 数据展示适配
    - 视觉状态管理
    - 列范围控制
    
    核心接口:
    - data(index, role) -> Any
    - setData(index, value, role) -> bool
    - rowCount(parent) -> int
    - columnCount(parent) -> int
    - flags(index) -> Qt.ItemFlags
```

##### TableView (表格视图)
```python
class TableView(QTableView):
    """表格视图 - 用户交互和显示"""
    
    主要职责:
    - 用户交互处理
    - 右键菜单
    - 快捷键支持
    - 选择状态管理
    - 滚动同步
    
    核心功能:
    - 单元格编辑
    - 行选择操作
    - 列拖拽排序
    - 上下文菜单
    - 快捷键绑定
```

## 3. 数据流设计

### 3.1 数据流向图
```
用户操作 → TableView → TableModel → DataManager → 文件系统
    ↑                                                      ↓
    ←─────────────── 状态更新 ←─────────────── 数据变更 ←────┘
```

### 3.2 核心数据流

#### 3.2.1 数据加载流程
```
1. 用户选择文件 → MainWindow._open_file()
2. MainWindow → DataManager.load_csv_data()
3. DataManager → CSV文件读取 → 内存数据结构
4. DataManager → TableModel.refresh_data()
5. TableModel → TableView 显示更新
```

#### 3.2.2 数据修改流程
```
1. 用户编辑单元格 → TableView.setData()
2. TableView → TableModel.setData()
3. TableModel → DataManager.set_cell_data()
4. DataManager → 数据更新 + 修改标记
5. DataManager → UndoManager.add_operation()
6. TableModel → dataChanged.emit() → TableView 视觉更新
```

#### 3.2.3 撤销重做流程
```
1. 用户触发撤销 → MainWindow._undo()
2. MainWindow → UndoManager.undo()
3. UndoManager → DataManager 状态恢复
4. DataManager → TableModel.refresh_data()
5. TableModel → TableView 显示更新
```

## 4. 性能优化设计

### 4.1 大文件处理优化

#### 4.1.1 分页加载机制
```python
# 虚拟化滚动 - 只渲染可见区域的数据
class VirtualizedTableModel:
    def data(self, index, role):
        # 只处理可见区域的数据请求
        if not self.is_visible(index):
            return None
        return self.get_cached_data(index)
```

#### 4.1.2 内存管理
- **延迟加载**: 只在需要时加载数据到内存
- **缓存策略**: 使用LRU缓存管理频繁访问的数据
- **垃圾回收**: 及时释放不需要的数据引用

#### 4.1.3 异步处理
```python
# 大文件操作使用异步处理
class AsyncDataManager:
    async def load_large_file(self, file_path):
        # 在后台线程中处理大文件
        with ThreadPoolExecutor() as executor:
            future = executor.submit(self._load_file_sync, file_path)
            return await asyncio.wrap_future(future)
```

### 4.2 界面响应优化

#### 4.2.1 批量操作优化
```python
# 批量更新时使用 beginResetModel/endResetModel
def batch_update(self, updates):
    self.beginResetModel()
    for update in updates:
        self._apply_update(update)
    self.endResetModel()
```

#### 4.2.2 视图更新优化
- **增量更新**: 只更新变化的部分
- **防抖机制**: 避免频繁的界面刷新
- **后台处理**: 耗时操作放在后台线程

#### 4.2.3 内存优化
```python
# 使用弱引用避免循环引用
from weakref import WeakValueDictionary

class ModelCache:
    def __init__(self):
        self._cache = WeakValueDictionary()
    
    def get_model(self, key):
        return self._cache.get(key)
```

### 4.3 算法优化

#### 4.3.1 搜索算法
```python
# 使用索引加速搜索
class SearchIndex:
    def __init__(self):
        self._index = {}  # 列值 -> 行索引映射
    
    def build_index(self, data):
        for row_idx, row in enumerate(data):
            for col_idx, value in enumerate(row):
                key = (col_idx, value)
                if key not in self._index:
                    self._index[key] = []
                self._index[key].append(row_idx)
    
    def search(self, column, value):
        return self._index.get((column, value), [])
```

#### 4.3.2 排序算法
```python
# 使用稳定的排序算法
def stable_sort(self, data, key_func):
    # 使用 Timsort 算法，保证稳定性
    return sorted(data, key=key_func)
```

## 5. 接口设计

### 5.1 核心接口定义

#### 5.1.1 DataManager 接口
```python
class IDataManager(ABC):
    """数据管理器接口"""
    
    @abstractmethod
    def load_csv_data(self, file_path: str) -> bool:
        """加载CSV文件"""
        pass
    
    @abstractmethod
    def save_csv_data(self, file_path: str) -> bool:
        """保存CSV文件"""
        pass
    
    @abstractmethod
    def get_data(self) -> Tuple[List[List[str]], List[str]]:
        """获取数据"""
        pass
    
    @abstractmethod
    def set_cell_data(self, row: int, col: int, value: str) -> bool:
        """设置单元格数据"""
        pass
    
    @abstractmethod
    def add_row(self, row_data: List[str]) -> bool:
        """添加行"""
        pass
    
    @abstractmethod
    def remove_row(self, row: int) -> bool:
        """删除行"""
        pass
    
    @abstractmethod
    def get_modified_rows_summary(self) -> List[Dict]:
        """获取修改行摘要"""
        pass
```

#### 5.1.2 UndoManager 接口
```python
class IUndoManager(ABC):
    """撤销管理器接口"""
    
    @abstractmethod
    def add_operation(self, operation_type: OperationType, 
                     data: Dict, description: str) -> None:
        """添加操作"""
        pass
    
    @abstractmethod
    def undo(self) -> bool:
        """撤销操作"""
        pass
    
    @abstractmethod
    def redo(self) -> bool:
        """重做操作"""
        pass
    
    @abstractmethod
    def can_undo(self) -> bool:
        """是否可以撤销"""
        pass
    
    @abstractmethod
    def can_redo(self) -> bool:
        """是否可以重做"""
        pass
```

#### 5.1.3 TableModel 接口
```python
class ITableModel(ABC):
    """表格模型接口"""
    
    @abstractmethod
    def data(self, index: QModelIndex, role: int = Qt.DisplayRole) -> Any:
        """获取数据"""
        pass
    
    @abstractmethod
    def setData(self, index: QModelIndex, value: Any, 
                role: int = Qt.EditRole) -> bool:
        """设置数据"""
        pass
    
    @abstractmethod
    def rowCount(self, parent: QModelIndex = QModelIndex()) -> int:
        """获取行数"""
        pass
    
    @abstractmethod
    def columnCount(self, parent: QModelIndex = QModelIndex()) -> int:
        """获取列数"""
        pass
    
    @abstractmethod
    def refresh_data(self) -> None:
        """刷新数据"""
        pass
```

### 5.2 信号接口定义

#### 5.2.1 TableView 信号
```python
class TableView(QTableView):
    # 数据变更信号
    cell_edited = Signal(int, int, str)  # row, col, new_value
    row_deleted = Signal(int)  # row_index
    column_moved = Signal(int, int, int)  # logical_index, old_visual_index, new_visual_index
    row_status_changed = Signal(list, str)  # row_indices, action (disable/enable)
    
    # 操作请求信号
    add_row_requested = Signal()  # 请求添加行
    delete_rows_requested = Signal(list)  # 请求删除行，参数是选中的行列表
```

#### 5.2.2 MainWindow 信号处理
```python
class MainWindow(QMainWindow):
    def _on_cell_edited(self, row: int, col: int, value: str):
        """处理单元格编辑"""
        pass
    
    def _on_row_deleted(self, row_index: int):
        """处理行删除"""
        pass
    
    def _on_column_moved(self, logical_index: int, old_visual_index: int, new_visual_index: int):
        """处理列移动"""
        pass
```

## 6. 配置管理

### 6.1 配置文件结构
```ini
[logging]
# 日志输出方式: console, file, both
output_mode = both
# 日志文件路径
log_file = qtable.log
# 日志级别: DEBUG, INFO, WARNING, ERROR
log_level = INFO

[ui]
# 默认窗口大小
window_width = 1200
window_height = 800
# 默认冻结列数
frozen_columns = 3
# 主题设置
theme = light

[performance]
# 大文件阈值 (MB)
large_file_threshold = 100
# 缓存大小 (MB)
cache_size = 50
# 异步处理开关
async_processing = true
```

### 6.2 配置管理类
```python
class ConfigManager:
    """配置管理器"""
    
    def __init__(self, config_file: str = "config.ini"):
        self.config_file = config_file
        self.config = self._load_config()
    
    def get_logging_config(self) -> Dict:
        """获取日志配置"""
        return {
            'output_mode': self.config.get('logging', 'output_mode', fallback='both'),
            'log_file': self.config.get('logging', 'log_file', fallback='qtable.log'),
            'log_level': self.config.get('logging', 'log_level', fallback='INFO')
        }
    
    def get_ui_config(self) -> Dict:
        """获取UI配置"""
        return {
            'window_width': self.config.getint('ui', 'window_width', fallback=1200),
            'window_height': self.config.getint('ui', 'window_height', fallback=800),
            'frozen_columns': self.config.getint('ui', 'frozen_columns', fallback=3),
            'theme': self.config.get('ui', 'theme', fallback='light')
        }
```

## 7. 错误处理设计

### 7.1 异常层次结构
```python
class QtableError(Exception):
    """Qtable基础异常类"""
    pass

class DataError(QtableError):
    """数据操作异常"""
    pass

class FileError(QtableError):
    """文件操作异常"""
    pass

class UIError(QtableError):
    """界面操作异常"""
    pass

class ConfigError(QtableError):
    """配置错误异常"""
    pass
```

### 7.2 错误处理策略
```python
class ErrorHandler:
    """错误处理器"""
    
    def handle_data_error(self, error: DataError):
        """处理数据错误"""
        QMessageBox.critical(None, "数据错误", str(error))
        self.logger.error(f"数据错误: {error}")
    
    def handle_file_error(self, error: FileError):
        """处理文件错误"""
        QMessageBox.critical(None, "文件错误", str(error))
        self.logger.error(f"文件错误: {error}")
    
    def handle_ui_error(self, error: UIError):
        """处理界面错误"""
        QMessageBox.warning(None, "界面错误", str(error))
        self.logger.warning(f"界面错误: {error}")
```

## 8. 测试策略

### 8.1 单元测试
```python
class TestDataManager(unittest.TestCase):
    """数据管理器测试"""
    
    def setUp(self):
        self.data_manager = DataManager()
    
    def test_load_csv_data(self):
        """测试CSV数据加载"""
        result = self.data_manager.load_csv_data("test_data.csv")
        self.assertTrue(result)
        self.assertEqual(self.data_manager.get_row_count(), 10)
    
    def test_add_row(self):
        """测试添加行"""
        row_data = ["test", "data"]
        result = self.data_manager.add_row(row_data)
        self.assertTrue(result)
```

### 8.2 集成测试
```python
class TestMainWindowIntegration(unittest.TestCase):
    """主窗口集成测试"""
    
    def setUp(self):
        self.app = QApplication([])
        self.window = MainWindow()
    
    def test_cell_editing(self):
        """测试单元格编辑"""
        # 模拟用户编辑操作
        self.window._on_cell_edited(0, 0, "new_value")
        # 验证数据更新
        data, _ = self.window._data_manager.get_data()
        self.assertEqual(data[0][0], "new_value")
```

### 8.3 性能测试
```python
class TestPerformance(unittest.TestCase):
    """性能测试"""
    
    def test_large_file_loading(self):
        """测试大文件加载性能"""
        start_time = time.time()
        self.data_manager.load_csv_data("large_file.csv")
        end_time = time.time()
        
        # 确保加载时间在可接受范围内
        self.assertLess(end_time - start_time, 5.0)  # 5秒内完成
```

## 9. 部署和分发

### 9.1 依赖管理
```toml
[tool.poetry.dependencies]
python = "^3.11, <3.13"
pyside6 = "^6.9.1"

[tool.poetry.group.dev.dependencies]
pytest = "^7.0.0"
pytest-qt = "^4.0.0"
black = "^22.0.0"
flake8 = "^5.0.0"
```

### 9.2 打包配置
```python
# setup.py
from setuptools import setup, find_packages

setup(
    name="qtable",
    version="2.0.0",
    description="Advanced CSV table editor with frontend-backend separation",
    author="Qtable Team",
    packages=find_packages(),
    install_requires=[
        "pyside6>=6.9.1",
    ],
    entry_points={
        "console_scripts": [
            "qtable=qtable.main:main",
        ],
    },
)
```

### 9.3 安装脚本
```bash
#!/bin/bash
# install.sh

echo "Installing Qtable..."

# 检查Python版本
python_version=$(python3 --version 2>&1 | grep -oP '\d+\.\d+')
if [[ $(echo "$python_version >= 3.11" | bc -l) -eq 0 ]]; then
    echo "Error: Python 3.11 or higher is required"
    exit 1
fi

# 安装依赖
pip install poetry
poetry install

# 创建配置文件
if [ ! -f "config.ini" ]; then
    cp config.ini.example config.ini
fi

echo "Installation completed!"
```

## 10. 维护和扩展

### 10.1 代码规范
- **PEP 8**: 遵循Python代码规范
- **类型注解**: 使用类型提示提高代码可读性
- **文档字符串**: 为所有公共接口添加文档
- **单元测试**: 保持高测试覆盖率

### 10.2 扩展点
```python
# 插件系统设计
class PluginManager:
    """插件管理器"""
    
    def register_plugin(self, plugin: BasePlugin):
        """注册插件"""
        pass
    
    def load_plugins(self):
        """加载插件"""
        pass

class BasePlugin(ABC):
    """插件基类"""
    
    @abstractmethod
    def initialize(self, main_window: MainWindow):
        """初始化插件"""
        pass
    
    @abstractmethod
    def cleanup(self):
        """清理插件"""
        pass
```

### 10.3 版本管理
- **语义化版本**: 遵循 MAJOR.MINOR.PATCH 格式
- **变更日志**: 维护详细的变更记录
- **向后兼容**: 保持API的向后兼容性

## 11. 总结

Qtable 采用前后端分离架构，通过清晰的模块划分和接口设计，实现了高性能、可扩展的CSV表格编辑器。主要特点包括：

1. **架构清晰**: 前后端分离，职责明确
2. **性能优化**: 大文件处理、内存管理、异步操作
3. **功能完整**: 数据编辑、撤销重做、变更跟踪
4. **用户友好**: 现代化界面、快捷键支持、右键菜单
5. **可维护性**: 完善的错误处理、日志记录、测试覆盖

该设计文档为项目的开发、维护和扩展提供了全面的指导。
