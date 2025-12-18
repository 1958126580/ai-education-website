"""
五年级 - Python进阶
完整代码示例集

本文件包含五年级所有课程的Python代码示例
重点：函数、模块、Turtle图形绘制

作者：巴彦淖尔市AI教育项目组
适用年级：五年级（10-11岁）
"""

# ============================================================================
# 第1课：函数入门 - 让代码更有组织
# ============================================================================

def lesson1_functions_intro():
    """
    课程目标:
    1. 理解函数的概念和作用
    2. 学会定义和调用函数
    3. 掌握函数参数和返回值
    """
    print("=" * 60)
    print("第1课：函数入门")
    print("=" * 60)
    
    # 第一部分：定义简单函数
    print("\n【第一部分：定义简单函数】")
    
    def greet():
        """打招呼函数"""
        print("你好！欢迎学习Python！")
    
    # 调用函数
    greet()
    greet()  # 可以多次调用
    
    # 第二部分：带参数的函数
    print("\n【第二部分：带参数的函数】")
    
    def greet_person(name):
        """向指定的人打招呼"""
        print(f"你好，{name}！")
    
    greet_person("小明")
    greet_person("小红")
    greet_person("老师")
    
    # 第三部分：带返回值的函数
    print("\n【第三部分：带返回值的函数】")
    
    def add(a, b):
        """计算两个数的和"""
        return a + b
    
    result = add(5, 3)
    print(f"5 + 3 = {result}")
    
    # 第四部分：实用函数示例
    print("\n【第四部分：实用函数示例】")
    
    def calculate_area(length, width):
        """计算长方形面积"""
        area = length * width
        return area
    
    def calculate_perimeter(length, width):
        """计算长方形周长"""
        perimeter = 2 * (length + width)
        return perimeter
    
    l = 5
    w = 3
    print(f"长方形：长{l}米，宽{w}米")
    print(f"面积：{calculate_area(l, w)}平方米")
    print(f"周长：{calculate_perimeter(l, w)}米")


# ============================================================================
# 第2课：列表操作进阶
# ============================================================================

def lesson2_advanced_lists():
    """
    课程目标：
    1. 掌握列表的高级操作
    2. 学会列表推导式
    3. 理解列表的常用方法
    """
    print("\n" + "=" * 60)
    print("第2课：列表操作进阶")
    print("=" * 60)
    
    # 第一部分：列表的创建和访问
    print("\n【第一部分：列表的创建和访问】")
    fruits = ["苹果", "香蕉", "橙子", "葡萄", "西瓜"]
    print(f"水果列表：{fruits}")
    print(f"第一个水果：{fruits[0]}")
    print(f"最后一个水果：{fruits[-1]}")
    print(f"前三个水果：{fruits[:3]}")
    
    # 第二部分：列表的修改
    print("\n【第二部分：列表的修改】")
    numbers = [1, 2, 3, 4, 5]
    print(f"原列表：{numbers}")
    
    numbers.append(6)  # 添加元素
    print(f"添加6后：{numbers}")
    
    numbers.insert(0, 0)  # 在开头插入
    print(f"在开头插入0：{numbers}")
    
    numbers.remove(3)  # 删除指定元素
    print(f"删除3后：{numbers}")
    
    # 第三部分：列表的遍历和处理
    print("\n【第三部分：列表的遍历和处理】")
    scores = [85, 92, 78, 95, 88]
    
    print("所有成绩：")
    for i, score in enumerate(scores, 1):
        print(f"  第{i}个成绩：{score}分")
    
    # 计算统计信息
    print(f"\n最高分：{max(scores)}")
    print(f"最低分：{min(scores)}")
    print(f"平均分：{sum(scores) / len(scores):.2f}")
    
    # 第四部分：列表推导式
    print("\n【第四部分：列表推导式】")
    
    # 生成1-10的平方
    squares = [x**2 for x in range(1, 11)]
    print(f"1-10的平方：{squares}")
    
    # 筛选及格成绩
    passed = [s for s in scores if s >= 60]
    print(f"及格成绩：{passed}")
    
    # 第五部分：列表排序
    print("\n【第五部分：列表排序】")
    numbers = [5, 2, 8, 1, 9, 3]
    print(f"原列表：{numbers}")
    
    sorted_asc = sorted(numbers)
    print(f"升序排序：{sorted_asc}")
    
    sorted_desc = sorted(numbers, reverse=True)
    print(f"降序排序：{sorted_desc}")


# ============================================================================
# 第3课：字典的使用
# ============================================================================

def lesson3_dictionaries():
    """
    课程目标：
    1. 理解字典的概念
    2. 掌握字典的创建和访问
    3. 学会使用字典存储复杂数据
    """
    print("\n" + "=" * 60)
    print("第3课：字典的使用")
    print("=" * 60)
    
    # 第一部分：创建和访问字典
    print("\n【第一部分：创建和访问字典】")
    student = {
        "name": "小明",
        "age": 11,
        "grade": 5,
        "scores": {
            "语文": 95,
            "数学": 92,
            "英语": 88
        }
    }
    
    print(f"学生姓名：{student['name']}")
    print(f"学生年龄：{student['age']}")
    print(f"数学成绩：{student['scores']['数学']}")
    
    # 第二部分：修改字典
    print("\n【第二部分：修改字典】")
    student["age"] = 12  # 修改值
    student["class"] = "五年级一班"  # 添加新键值对
    print(f"更新后的学生信息：")
    for key, value in student.items():
        if key != "scores":
            print(f"  {key}: {value}")
    
    # 第三部分：遍历字典
    print("\n【第三部分：遍历字典】")
    print("各科成绩：")
    for subject, score in student["scores"].items():
        print(f"  {subject}：{score}分")
    
    # 第四部分：字典的实际应用
    print("\n【第四部分：字典的实际应用 - 班级成绩管理】")
    class_scores = {
        "小明": {"语文": 95, "数学": 92, "英语": 88},
        "小红": {"语文": 88, "数学": 95, "英语": 90},
        "小刚": {"语文": 92, "数学": 88, "英语": 85}
    }
    
    print("班级成绩表：")
    print(f"{'姓名':<8} {'语文':<6} {'数学':<6} {'英语':<6} {'平均分':<8}")
    print("-" * 40)
    
    for name, scores in class_scores.items():
        avg = sum(scores.values()) / len(scores)
        print(f"{name:<8} {scores['语文']:<6} {scores['数学']:<6} "
              f"{scores['英语']:<6} {avg:<8.2f}")


# ============================================================================
# 第4课：模块的导入和使用
# ============================================================================

def lesson4_modules():
    """
    课程目标：
    1. 理解模块的概念
    2. 学会导入和使用标准库
    3. 掌握常用模块的使用
    """
    print("\n" + "=" * 60)
    print("第4课：模块的导入和使用")
    print("=" * 60)
    
    # 第一部分：math模块
    print("\n【第一部分：math模块 - 数学计算】")
    import math
    
    print(f"圆周率π：{math.pi}")
    print(f"自然常数e：{math.e}")
    print(f"5的平方根：{math.sqrt(25)}")
    print(f"2的3次方：{math.pow(2, 3)}")
    print(f"向上取整ceil(3.2)：{math.ceil(3.2)}")
    print(f"向下取整floor(3.8)：{math.floor(3.8)}")
    
    # 计算圆的面积和周长
    radius = 5
    area = math.pi * radius ** 2
    circumference = 2 * math.pi * radius
    print(f"\n半径为{radius}的圆：")
    print(f"  面积：{area:.2f}")
    print(f"  周长：{circumference:.2f}")
    
    # 第二部分：random模块
    print("\n【第二部分：random模块 - 随机数】")
    import random
    
    print("生成随机数：")
    print(f"  0-1之间的随机小数：{random.random():.4f}")
    print(f"  1-10之间的随机整数：{random.randint(1, 10)}")
    print(f"  1-100之间的随机整数：{random.randint(1, 100)}")
    
    # 随机选择
    fruits = ["苹果", "香蕉", "橙子", "葡萄"]
    print(f"\n随机选择一个水果：{random.choice(fruits)}")
    
    # 打乱列表
    numbers = [1, 2, 3, 4, 5]
    random.shuffle(numbers)
    print(f"打乱后的列表：{numbers}")
    
    # 第三部分：datetime模块
    print("\n【第三部分：datetime模块 - 日期和时间】")
    from datetime import datetime, timedelta
    
    now = datetime.now()
    print(f"当前时间：{now.strftime('%Y年%m月%d日 %H:%M:%S')}")
    print(f"今天是星期{now.weekday() + 1}")
    
    # 计算日期
    tomorrow = now + timedelta(days=1)
    print(f"明天：{tomorrow.strftime('%Y年%m月%d日')}")
    
    next_week = now + timedelta(weeks=1)
    print(f"下周的今天：{next_week.strftime('%Y年%m月%d日')}")


# ============================================================================
# 第5课：Turtle图形绘制
# ============================================================================

def lesson5_turtle_graphics():
    """
    课程目标：
    1. 学会使用turtle模块
    2. 掌握基本图形绘制
    3. 创作有趣的图案
    
    注意：此代码需要图形界面支持
    """
    print("\n" + "=" * 60)
    print("第5课：Turtle图形绘制")
    print("=" * 60)
    
    print("\nTurtle绘图示例代码：")
    print("""
# 导入turtle模块
import turtle

# 创建画布和画笔
screen = turtle.Screen()
screen.title("五年级 - Turtle绘图")
screen.bgcolor("white")

pen = turtle.Turtle()
pen.speed(2)  # 设置绘图速度

# 示例1：绘制正方形
def draw_square(size):
    for _ in range(4):
        pen.forward(size)
        pen.right(90)

print("绘制正方形...")
pen.color("blue")
draw_square(100)

# 示例2：绘制多边形
def draw_polygon(sides, size):
    angle = 360 / sides
    for _ in range(sides):
        pen.forward(size)
        pen.right(angle)

pen.penup()
pen.goto(150, 0)
pen.pendown()
pen.color("red")
print("绘制六边形...")
draw_polygon(6, 60)

# 示例3：绘制彩色螺旋
pen.penup()
pen.goto(-150, 0)
pen.pendown()
colors = ["red", "orange", "yellow", "green", "blue", "purple"]
print("绘制彩色螺旋...")
for i in range(36):
    pen.color(colors[i % 6])
    pen.forward(i * 2)
    pen.right(59)

# 示例4：绘制星星
def draw_star(size):
    for _ in range(5):
        pen.forward(size)
        pen.right(144)

pen.penup()
pen.goto(0, -150)
pen.pendown()
pen.color("gold")
print("绘制星星...")
draw_star(100)

print("\\n绘图完成！点击窗口关闭。")
screen.exitonclick()
""")
    
    print("\n💡 学习提示：")
    print("1. 在本地Python环境中运行上述代码")
    print("2. 尝试修改颜色、大小、形状")
    print("3. 创作自己的图案")
    print("4. 可以绘制房子、树、太阳等组合图形")


# ============================================================================
# 第6课：综合项目 - 猜数字游戏
# ============================================================================

def lesson6_number_guessing_game():
    """
    课程目标：
    1. 综合运用所学知识
    2. 实现完整的小游戏
    3. 培养程序设计思维
    """
    print("\n" + "=" * 60)
    print("第6课：综合项目 - 猜数字游戏")
    print("=" * 60)
    
    import random
    
    def play_game():
        """猜数字游戏主函数"""
        print("\n🎮 欢迎来到猜数字游戏！")
        print("我想了一个1-100之间的数字，你能猜到吗？")
        
        # 生成随机数
        secret_number = random.randint(1, 100)
        attempts = 0
        max_attempts = 7
        
        while attempts < max_attempts:
            attempts += 1
            remaining = max_attempts - attempts + 1
            
            try:
                guess = int(input(f"\n第{attempts}次猜测（还剩{remaining}次机会）："))
                
                if guess < 1 or guess > 100:
                    print("❌ 请输入1-100之间的数字！")
                    attempts -= 1  # 不计入次数
                    continue
                
                if guess == secret_number:
                    print(f"🎉 恭喜你！猜对了！")
                    print(f"你用了{attempts}次就猜中了！")
                    
                    # 评价
                    if attempts <= 3:
                        print("⭐⭐⭐ 太厉害了！")
                    elif attempts <= 5:
                        print("⭐⭐ 很不错！")
                    else:
                        print("⭐ 继续加油！")
                    return True
                    
                elif guess < secret_number:
                    print("📈 太小了！往大了猜")
                else:
                    print("📉 太大了！往小了猜")
                    
            except ValueError:
                print("❌ 请输入有效的数字！")
                attempts -= 1
        
        print(f"\n😢 游戏结束！正确答案是：{secret_number}")
        return False
    
    # 开始游戏
    play_game()
    
    print("\n💡 扩展思考：")
    print("1. 如何让游戏可以重复玩？")
    print("2. 如何记录最佳成绩？")
    print("3. 如何添加难度选择？")


# ============================================================================
# 主程序
# ============================================================================

def main():
    """运行所有五年级课程示例"""
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 15 + "五年级 Python 课程示例" + " " * 15 + "║")
    print("║" + " " * 10 + "巴彦淖尔市中小学AI通识课程" + " " * 10 + "║")
    print("╚" + "=" * 58 + "╝")
    
    # 运行所有课程
    lesson1_functions_intro()
    lesson2_advanced_lists()
    lesson3_dictionaries()
    lesson4_modules()
    lesson5_turtle_graphics()
    lesson6_number_guessing_game()
    
    print("\n" + "=" * 60)
    print("🎉 所有课程示例运行完成！")
    print("=" * 60)
    print("\n💡 学习建议：")
    print("1. 多练习函数的定义和使用")
    print("2. 熟练掌握列表和字典操作")
    print("3. 尝试使用不同的模块")
    print("4. 用Turtle创作自己的作品")
    print("\n祝你学习愉快！🚀")


if __name__ == "__main__":
    main()
