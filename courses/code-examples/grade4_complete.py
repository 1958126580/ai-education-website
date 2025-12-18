"""
四年级 - Python入门
完整代码示例集

本文件包含四年级所有课程的Python代码示例
每个示例都有详细的中文注释和教学说明

作者：巴彦淖尔市AI教育项目组
适用年级：四年级（9-10岁）
"""

# ============================================================================
# 第1课：Hello World - 我的第一个Python程序
# ============================================================================

def lesson1_hello_world():
    """
    课程目标：
    1. 认识Python编程环境
    2. 学会使用print()函数输出信息
    3. 理解程序的基本结构
    """
    print("=" * 60)
    print("第1课：Hello World - 我的第一个Python程序")
    print("=" * 60)
    
    # 最简单的Python程序
    print("Hello, World!")
    print("你好，世界！")
    
    # 输出多行信息
    print("我叫Python")
    print("我是一种编程语言")
    print("很高兴认识你！")
    
    # 使用特殊字符
    print("\n")  # 换行
    print("这是第一行")
    print("这是第二行")
    
    # 输出表情和符号
    print("😊 Python很有趣！")
    print("⭐" * 10)
    
    print("\n💡 课后练习：")
    print("1. 修改代码，输出你自己的问候语")
    print("2. 尝试输出你喜欢的图案")


# ============================================================================
# 第2课：变量与数据类型
# ============================================================================

def lesson2_variables_and_types():
    """
    课程目标：
    1. 理解变量的概念
    2. 掌握基本数据类型（字符串、整数、浮点数）
    3. 学会使用变量进行计算
    """
    print("\n" + "=" * 60)
    print("第2课：变量与数据类型")
    print("=" * 60)
    
    # 第一部分：认识变量
    print("\n【第一部分：认识变量】")
    name = "小明"
    age = 10
    height = 1.45
    is_student = True
    
    print(f"姓名：{name}")
    print(f"年龄：{age}岁")
    print(f"身高：{height}米")
    print(f"是学生吗？{is_student}")
    
    # 第二部分：数据类型
    print("\n【第二部分：数据类型】")
    print(f"name的类型是：{type(name)}")
    print(f"age的类型是：{type(age)}")
    print(f"height的类型是：{type(height)}")
    print(f"is_student的类型是：{type(is_student)}")
    
    # 第三部分：类型转换
    print("\n【第三部分：类型转换】")
    age_str = str(age)
    print(f"年龄转换为字符串：'{age_str}'")
    
    number_str = "100"
    number_int = int(number_str)
    print(f"字符串'{number_str}'转换为整数：{number_int}")
    
    # 第四部分：简单计算
    print("\n【第四部分：简单计算】")
    a = 10
    b = 3
    print(f"{a} + {b} = {a + b}")
    print(f"{a} - {b} = {a - b}")
    print(f"{a} × {b} = {a * b}")
    print(f"{a} ÷ {b} = {a / b:.2f}")
    print(f"{a} 的平方 = {a ** 2}")
    
    # 第五部分：实践练习
    print("\n【第五部分：实践练习】")
    length = 5
    width = 3
    area = length * width
    print(f"长方形长{length}米，宽{width}米，面积是{area}平方米")
    
    chinese = 95
    math = 88
    english = 92
    average = (chinese + math + english) / 3
    print(f"三科平均分是：{average:.2f}分")


# ============================================================================
# 第3课：字符串操作
# ============================================================================

def lesson3_string_operations():
    """
    课程目标：
    1. 掌握字符串的基本操作
    2. 学会字符串拼接和格式化
    3. 了解常用字符串方法
    """
    print("\n" + "=" * 60)
    print("第3课：字符串操作")
    print("=" * 60)
    
    # 字符串拼接
    print("\n【字符串拼接】")
    first_name = "张"
    last_name = "三"
    full_name = first_name + last_name
    print(f"姓：{first_name}")
    print(f"名：{last_name}")
    print(f"全名：{full_name}")
    
    # 字符串重复
    print("\n【字符串重复】")
    star = "⭐"
    print(star * 5)
    
    # 字符串格式化
    print("\n【字符串格式化】")
    name = "小红"
    age = 10
    score = 95.5
    
    # 方法1：f-string（推荐）
    message1 = f"{name}今年{age}岁，考了{score}分"
    print(message1)
    
    # 方法2：format()
    message2 = "{}今年{}岁，考了{}分".format(name, age, score)
    print(message2)
    
    # 字符串方法
    print("\n【字符串方法】")
    text = "Hello Python"
    print(f"原字符串：{text}")
    print(f"转大写：{text.upper()}")
    print(f"转小写：{text.lower()}")
    print(f"字符串长度：{len(text)}")
    print(f"替换：{text.replace('Python', 'World')}")


# ============================================================================
# 第4课：条件判断
# ============================================================================

def lesson4_conditionals():
    """
    课程目标：
    1. 理解条件判断的概念
    2. 掌握if-elif-else语句
    3. 学会使用比较运算符
    """
    print("\n" + "=" * 60)
    print("第4课：条件判断")
    print("=" * 60)
    
    # 简单的if语句
    print("\n【简单的if语句】")
    score = 85
    if score >= 60:
        print(f"分数{score}，及格了！✓")
    
    # if-else语句
    print("\n【if-else语句】")
    age = 10
    if age >= 18:
        print("你是成年人")
    else:
        print("你还是未成年人")
    
    # if-elif-else语句
    print("\n【if-elif-else语句】")
    score = 92
    if score >= 90:
        print(f"分数{score}，等级：优秀 ⭐⭐⭐")
    elif score >= 80:
        print(f"分数{score}，等级：良好 ⭐⭐")
    elif score >= 70:
        print(f"分数{score}，等级：中等 ⭐")
    elif score >= 60:
        print(f"分数{score}，等级：及格 ✓")
    else:
        print(f"分数{score}，等级：不及格 ✗")
    
    # 比较运算符
    print("\n【比较运算符】")
    a = 10
    b = 5
    print(f"{a} > {b} : {a > b}")
    print(f"{a} < {b} : {a < b}")
    print(f"{a} == {b} : {a == b}")
    print(f"{a} != {b} : {a != b}")
    print(f"{a} >= {b} : {a >= b}")
    print(f"{a} <= {b} : {a <= b}")


# ============================================================================
# 第5课：循环 - for循环
# ============================================================================

def lesson5_for_loops():
    """
    课程目标：
    1. 理解循环的概念
    2. 掌握for循环的使用
    3. 学会使用range()函数
    """
    print("\n" + "=" * 60)
    print("第5课：循环 - for循环")
    print("=" * 60)
    
    # 基本的for循环
    print("\n【基本的for循环】")
    print("数字1到5：")
    for i in range(1, 6):
        print(f"  {i}")
    
    # 遍历字符串
    print("\n【遍历字符串】")
    word = "Python"
    print(f"'{word}'的每个字母：")
    for letter in word:
        print(f"  {letter}")
    
    # 打印图案
    print("\n【打印图案】")
    print("星星金字塔：")
    for i in range(1, 6):
        print("⭐" * i)
    
    # 计算总和
    print("\n【计算总和】")
    total = 0
    for i in range(1, 11):
        total += i
    print(f"1到10的和是：{total}")
    
    # 九九乘法表（部分）
    print("\n【九九乘法表（1-5）】")
    for i in range(1, 6):
        for j in range(1, i + 1):
            print(f"{j}×{i}={i*j:2d}", end="  ")
        print()


# ============================================================================
# 主程序：运行所有课程示例
# ============================================================================

def main():
    """
    运行所有四年级课程示例
    """
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 15 + "四年级 Python 课程示例" + " " * 15 + "║")
    print("║" + " " * 10 + "巴彦淖尔市中小学AI通识课程" + " " * 10 + "║")
    print("╚" + "=" * 58 + "╝")
    
    # 运行所有课程
    lesson1_hello_world()
    lesson2_variables_and_types()
    lesson3_string_operations()
    lesson4_conditionals()
    lesson5_for_loops()
    
    print("\n" + "=" * 60)
    print("🎉 所有课程示例运行完成！")
    print("=" * 60)
    print("\n💡 学习建议：")
    print("1. 仔细阅读每个示例的注释")
    print("2. 尝试修改代码，观察结果变化")
    print("3. 完成每课后的练习题")
    print("4. 遇到问题及时向老师请教")
    print("\n祝你学习愉快！🚀")


if __name__ == "__main__":
    main()
