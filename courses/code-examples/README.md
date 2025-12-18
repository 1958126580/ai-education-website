# AI 通识课程 - Python 代码示例集

## 📚 课程代码概览

本目录包含巴彦淖尔市中小学 AI 通识课程的所有 Python 代码示例，覆盖四年级到九年级的完整学习路径。

## 📂 文件列表

### 四年级 - Python 入门

**文件**: `grade4_complete.py`

**学习内容**:

- Hello World 程序
- 变量与数据类型
- 字符串操作
- 条件判断
- for 循环基础

**运行方式**:

```bash
python grade4_complete.py
```

---

### 五年级 - Python 进阶

**文件**: `grade5_complete.py`

**学习内容**:

- 函数定义与使用
- 列表高级操作
- 字典数据结构
- 模块导入（math, random, datetime）
- Turtle 图形绘制
- 综合项目：猜数字游戏

**运行方式**:

```bash
python grade5_complete.py
```

---

### 六年级 - 数据处理

**文件**: `grade6_complete.py`

**学习内容**:

- 文件读写操作
- 数据统计与分析
- 文本可视化
- CSV 文件处理
- 综合项目：学生成绩管理系统

**运行方式**:

```bash
python grade6_complete.py
```

---

### 七年级 - 算法与编程

**文件**: `grade7_complete.py`

**学习内容**:

- 面向对象编程（OOP）
- 排序算法（冒泡、选择、插入）
- 查找算法（线性、二分）
- 递归算法
- matplotlib 数据可视化
- 综合项目：成绩分析系统

**依赖库**:

```bash
pip install matplotlib
```

**运行方式**:

```bash
python grade7_complete.py
```

---

### 八年级 - 机器学习入门

**文件**: `grade8_complete.py`

**学习内容**:

- 机器学习概述
- 线性回归详解
- 逻辑回归与分类
- 决策树基础
- 模型评估与交叉验证
- scikit-learn 库使用

**依赖库**:

```bash
pip install scikit-learn numpy pandas matplotlib
```

**运行方式**:

```bash
python grade8_complete.py
```

---

### 九年级 - 深度学习与项目

**文件**: `grade9_complete.py`

**学习内容**:

- 神经网络基础
- 反向传播与训练
- TensorFlow/Keras 框架
- 图像识别项目
- 自然语言处理入门
- 毕业项目指导

**依赖库**:

```bash
pip install tensorflow numpy pillow matplotlib
```

**运行方式**:

```bash
python grade9_complete.py
```

---

## 🚀 快速开始

### 1. 环境准备

确保已安装 Python 3.7 或更高版本：

```bash
python --version
```

### 2. 安装依赖

根据年级安装相应的依赖库：

**四年级到六年级**（无需额外依赖）:

```bash
# 直接运行即可
python grade4_complete.py
```

**七年级**:

```bash
pip install matplotlib
python grade7_complete.py
```

**八年级**:

```bash
pip install scikit-learn numpy pandas matplotlib
python grade8_complete.py
```

**九年级**:

```bash
pip install tensorflow numpy pillow matplotlib
python grade9_complete.py
```

### 3. 运行代码

每个文件都可以独立运行，会依次执行该年级的所有课程示例：

```bash
python gradeX_complete.py
```

## 📖 学习建议

### 循序渐进

1. 按年级顺序学习，不要跳级
2. 每个示例都要亲自运行和测试
3. 尝试修改代码参数，观察结果变化

### 动手实践

1. 完成每课后的练习题
2. 尝试编写自己的变体程序
3. 将所学应用到实际问题中

### 深入理解

1. 仔细阅读代码注释
2. 理解每个函数的作用
3. 思考为什么要这样实现

### 项目驱动

1. 从小项目开始练习
2. 逐步增加项目复杂度
3. 完成九年级的毕业项目

## 💡 常见问题

### Q1: 代码运行出错怎么办？

**A**:

1. 检查 Python 版本是否符合要求
2. 确认已安装所需的依赖库
3. 查看错误信息，定位问题
4. 向老师或同学求助

### Q2: 如何在线运行代码？

**A**:

1. 访问网站的"代码练习"页面
2. 复制代码到在线编辑器
3. 点击运行按钮

### Q3: 某些库安装失败怎么办？

**A**:

```bash
# 使用国内镜像源
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple <package-name>
```

### Q4: 如何保存自己的修改？

**A**:

1. 复制代码到新文件
2. 修改并保存
3. 使用版本控制（如 Git）管理代码

## 🎯 学习路径

```
四年级: Python基础
    ↓
五年级: 函数与模块
    ↓
六年级: 数据处理
    ↓
七年级: 算法与OOP
    ↓
八年级: 机器学习
    ↓
九年级: 深度学习
    ↓
毕业项目
```

## 📝 代码规范

所有代码遵循以下规范：

- ✅ 详细的中文注释
- ✅ 清晰的函数文档字符串
- ✅ 规范的命名方式
- ✅ 完整的示例和测试
- ✅ 课后练习题

## 🌟 特色功能

### 1. 模块化设计

每个年级的代码都按课程组织，可以单独运行每一课

### 2. 渐进式学习

从简单到复杂，循序渐进

### 3. 实战项目

每个年级都包含综合项目

### 4. 完整注释

每行关键代码都有中文注释

## 📞 获取帮助

- 📧 Email: ai-edu@bynr.edu.cn
- 👨‍🏫 教师版网站: [teacher/index.html](../../teacher/index.html)
- 👨‍🎓 学生版网站: [student/index.html](../../student/index.html)

## 📄 许可证

本课程代码仅供教学使用。

---

**巴彦淖尔市中小学人工智能通识教育项目组**  
© 2024 保留所有权利
