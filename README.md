# Qtable - 高级CSV数据表格编辑器

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![PySide6](https://img.shields.io/badge/PySide6-6.9.1+-green.svg)](https://pypi.org/project/PySide6/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Qtable 是一个基于 PySide6 开发的高级 CSV 数据表格编辑器，采用前后端分离架构设计。该程序提供了强大的数据处理能力，支持大文件操作、实时修改跟踪、撤销重做、列冻结、拖拽排序等功能。

## ✨ 主要特性

- 📊 **双视图表格**: 支持列冻结，左侧显示固定列，右侧可滚动查看
- 🔄 **实时修改跟踪**: 自动标记修改的单元格，支持颜色区分
- ↩️ **撤销重做**: 完整的操作历史管理，支持无限撤销和重做
- 🎯 **列管理**: 支持列标识、冻结、拖拽排序
- 📝 **变更记录**: 详细的操作日志和变更历史
- 🚀 **高性能**: 优化的大文件处理能力
- 🎨 **现代化界面**: 直观易用的用户界面
- 🔧 **前后端分离**: 清晰的架构设计，易于维护和扩展

## 🚀 快速开始

### 系统要求

- **Python**: 3.11 或更高版本
- **操作系统**: Windows 10+, macOS 10.14+, Linux
- **内存**: 建议 4GB 以上

### 安装步骤

#### 方法一：使用 Poetry（推荐）

```bash
# 克隆项目
git clone <repository-url>
cd Qtable

# 安装 Poetry（如果未安装）
pip install poetry

# 安装依赖
poetry install

# 运行程序
poetry run python main_new.py
```

#### 方法二：直接安装

```bash
# 安装依赖
pip install pyside6

# 运行程序
python main_new.py
```

### 首次使用

1. 启动程序后，您将看到一个空的主窗口
2. 程序会自动创建配置文件 `config.ini`
3. 可以通过菜单栏的"文件" → "打开"来加载 CSV 文件

## 📖 文档

- [设计文档](DESIGN_DOCUMENT.md) - 详细的系统架构和设计说明
- [API参考](API_REFERENCE.md) - 完整的API接口文档
- [用户手册](USER_MANUAL.md) - 详细的使用指南和操作说明

## 🏗️ 项目结构

```
Qtable/
├── src/                          # 源代码目录
│   ├── backend/                  # 后端模块
│   │   ├── data_manager.py      # 数据管理器
│   │   └── undo_manager.py      # 撤销管理器
│   ├── frontend/                 # 前端模块
│   │   ├── main_window.py       # 主窗口
│   │   ├── table_model.py       # 表格模型
│   │   ├── table_view.py        # 表格视图
│   │   └── dialogs/             # 对话框组件
│   └── __init__.py
├── main_new.py                   # 主程序入口
├── pyproject.toml               # 项目配置
├── config.ini                   # 配置文件
├── README.md                    # 项目说明
├── DESIGN_DOCUMENT.md           # 设计文档
├── API_REFERENCE.md             # API文档
└── USER_MANUAL.md               # 用户手册
```

## 🎯 核心功能

### 数据编辑
- 单元格编辑和验证
- 行/列的添加、删除、插入
- 批量操作支持
- 数据格式转换
- 行插入（支持多种填充模式）

### 列管理
- 列标识和冻结
- 拖拽排序
- 列宽调整
- 列范围控制

### 修改跟踪
- 实时修改标记
- 颜色区分不同状态
- 变更历史记录
- 操作日志

### 撤销重做
- 无限撤销/重做
- 操作历史管理
- 状态恢复
- 批量操作支持

### 文件操作
- CSV文件读写
- 大文件优化处理
- 编码自动检测
- 文件格式验证

## 🔧 技术架构

### 前后端分离设计
- **前端**: 负责UI展示和用户交互
- **后端**: 负责数据处理和业务逻辑
- **通信**: 通过Qt信号槽机制进行通信

### 核心组件
- **DataManager**: 数据管理和状态跟踪
- **UndoManager**: 操作历史和撤销重做
- **TableModel**: Qt数据模型适配器
- **TableView**: 用户交互和显示
- **MainWindow**: 主窗口和协调器

### 性能优化
- 大文件异步处理
- 内存管理优化
- 视图更新优化
- 缓存策略

## 📝 使用示例

### 基本操作

```python
from src.backend.data_manager import DataManager
from src.frontend.main_window import MainWindow
from PySide6.QtWidgets import QApplication
import sys

# 创建应用程序
app = QApplication(sys.argv)

# 创建数据管理器
data_manager = DataManager()

# 加载数据
data_manager.load_csv_data("data.csv")

# 创建主窗口
window = MainWindow()
window.show()

# 运行应用程序
sys.exit(app.exec())
```

### 数据操作

```python
# 获取数据
data, headers = data_manager.get_data()

# 修改单元格
data_manager.set_cell_data(0, 0, "新值")

# 添加行
new_row = ["新行", "数据"]
data_manager.add_row(new_row)

# 删除行
data_manager.remove_row(0)

# 检查修改状态
if data_manager.is_cell_modified(0, 0):
    print("单元格已被修改")
```

## 🛠️ 开发指南

### 环境设置

```bash
# 安装开发依赖
poetry install --with dev

# 运行测试
poetry run pytest

# 代码格式化
poetry run black src/
poetry run flake8 src/
```

### 代码规范
- 遵循 PEP 8 代码规范
- 使用类型注解
- 添加文档字符串
- 保持高测试覆盖率

### 贡献指南
1. Fork 项目
2. 创建功能分支
3. 提交更改
4. 推送到分支
5. 创建 Pull Request

## 📊 性能基准

| 操作 | 小文件 (<1MB) | 中等文件 (1-10MB) | 大文件 (>10MB) |
|------|---------------|------------------|----------------|
| 加载时间 | <1秒 | 1-5秒 | 5-30秒 |
| 编辑响应 | 即时 | 即时 | <100ms |
| 内存使用 | <50MB | 50-200MB | 200MB+ |

## 🐛 已知问题

- 超大文件（>100MB）可能需要较长加载时间
- 某些特殊字符在CSV中可能需要转义
- 在低内存环境下可能出现性能问题

## 🔮 未来计划

- [ ] 支持更多文件格式（Excel、JSON等）
- [ ] 添加数据分析和可视化功能
- [ ] 实现插件系统
- [ ] 支持云端同步
- [ ] 添加协作编辑功能
- [ ] 优化大文件处理性能

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 🤝 贡献

欢迎贡献代码！请查看 [贡献指南](CONTRIBUTING.md) 了解详情。

## 📞 支持

- **文档**: [用户手册](USER_MANUAL.md)
- **问题反馈**: [GitHub Issues](https://github.com/your-repo/qtable/issues)
- **讨论**: [GitHub Discussions](https://github.com/your-repo/qtable/discussions)

## 🙏 致谢

感谢所有为这个项目做出贡献的开发者和用户！

---

**Qtable** - 让数据处理更简单、更高效！
