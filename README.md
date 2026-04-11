# Python 零基础趣味实战课（8章）

欢迎来到你的 Python 学习项目！
这套课程为零基础设计，目标是：**看得懂、跑得通、做得出**。

## 项目结构说明

- 每章都有 4 个文件：
   - `章节讲解.md`：通俗讲解核心知识
   - `互动讲义.ipynb`：交互式讲义（代码+说明）
   - `填空练习.py`：填空式练习（含 `# TODO`）
   - `常见报错解析.md`：新手高频报错与中文解析

建议学习顺序：按 `01` 到 `08` 依次完成。

## 一、在 VS Code 安装 Python 与 Jupyter 插件（图文步骤）

> 下面用“文字 + 图标位置提示”做图文化说明。你可以对照界面一步步操作。

### 1) 安装 Python 插件

1. 打开 VS Code。
2. 点击左侧活动栏的扩展图标（小方块图标）。
3. 在搜索框输入：`Python`。
4. 找到发布者为 **Microsoft** 的 `Python` 插件，点击安装。

图示定位：
- 左侧栏：`Extensions`（扩展）图标
- 搜索框：窗口上方的扩展搜索输入框
- 目标插件：`Python (Microsoft)`

### 2) 安装 Jupyter 插件

1. 保持在扩展页面。
2. 搜索：`Jupyter`。
3. 安装发布者为 **Microsoft** 的 `Jupyter` 插件。

图示定位：
- 扩展页搜索框输入 `Jupyter`
- 目标插件：`Jupyter (Microsoft)`

### 3) 验证是否安装成功

1. 打开任意 `.py` 文件，右下角应可看到 Python 解释器信息。
2. 打开任意 `.ipynb` 文件，顶部应出现 `Run`、`Select Kernel` 等按钮。

## 二、安装并切换 Jupyter Notebook 环境（含解释器选择）

> 你可以把“解释器”理解为“程序翻译官”：它负责把 Python 代码翻译给电脑执行。

### 方案 A：使用系统 Python（最简单）

1. 先安装 Python（建议 3.11+）。
2. 打开 VS Code 终端，执行：

```bash
pip install notebook ipykernel
```

3. 在 VS Code 中按 `Ctrl+Shift+P`，输入并选择：`Python: Select Interpreter`。
4. 选择你刚安装的 Python 解释器。
5. 打开 `.ipynb` 文件，点击右上角 `Select Kernel`，选择同一个解释器。

### 方案 B：使用虚拟环境（推荐，干净不冲突）

1. 在项目根目录打开终端，执行：

```bash
python -m venv .venv
```

2. 激活环境：

Windows PowerShell：

```powershell
.\.venv\Scripts\Activate.ps1
```

3. 安装 Notebook 依赖：

```bash
pip install notebook ipykernel
```

4. 在 VS Code 中选择解释器：
   - 命令面板执行 `Python: Select Interpreter`
   - 选择 `.venv` 对应解释器
5. 打开 `.ipynb` 后，在 `Select Kernel` 里选择 `.venv`。

### 常见现象与处理

- 现象：Notebook 一直提示 “No Kernel”。
- 处理：先确认已安装 `Python` 与 `Jupyter` 插件，再重新选择解释器和 Kernel。


## 三、如何使用这套课程

1. 先读章节 `章节讲解.md`（理解概念）。
2. 打开 `互动讲义.ipynb`，按顺序运行代码单元（运行即所得）。
3. 完成 `填空练习.py` 中的 `# TODO` 填空练习。
4. 卡住时先看 `常见报错解析.md`，再向 Copilot 提问。

## 四、学习建议（给零基础同学）

- 每天 30 到 60 分钟即可，坚持比突击更重要。
- 不要怕报错，报错是编程学习的“导航牌”。
- 每章至少自己改动 2 次示例代码，观察输出变化。

你已经迈出最关键的一步了，继续往下学就会越来越顺手。
