"""
七年级 - 算法与编程
完整代码示例集

本文件包含七年级所有课程的Python代码示例
重点：面向对象编程、算法思维、数据可视化

作者：巴彦淖尔市AI教育项目组
适用年级：七年级（12-13岁）
"""

# ============================================================================
# 第1课：面向对象编程基础
# ============================================================================

def lesson1_oop_basics():
    """
    课程目标：
    1. 理解类和对象的概念
    2. 学会定义类和创建对象
    3. 掌握类的属性和方法
    """
    print("=" * 60)
    print("第1课：面向对象编程基础")
    print("=" * 60)
    
    # 第一部分：定义简单的类
    print("\n【第一部分：定义简单的类】")
    
    class Student:
        """学生类"""
        
        def __init__(self, name, age, grade):
            """初始化方法"""
            self.name = name
            self.age = age
            self.grade = grade
            self.scores = []
        
        def add_score(self, subject, score):
            """添加成绩"""
            self.scores.append({"subject": subject, "score": score})
            print(f"✓ 已为{self.name}添加{subject}成绩：{score}分")
        
        def get_average(self):
            """计算平均分"""
            if not self.scores:
                return 0
            total = sum(s["score"] for s in self.scores)
            return total / len(self.scores)
        
        def display_info(self):
            """显示学生信息"""
            print(f"\n学生信息：")
            print(f"  姓名：{self.name}")
            print(f"  年龄：{self.age}岁")
            print(f"  年级：{self.grade}")
            if self.scores:
                print(f"  平均分：{self.get_average():.2f}")
    
    # 创建对象
    student1 = Student("小明", 13, "七年级")
    student1.add_score("语文", 95)
    student1.add_score("数学", 92)
    student1.add_score("英语", 88)
    student1.display_info()
    
    # 第二部分：类的继承
    print("\n【第二部分：类的继承】")
    
    class Person:
        """人类（基类）"""
        
        def __init__(self, name, age):
            self.name = name
            self.age = age
        
        def introduce(self):
            print(f"我叫{self.name}，今年{self.age}岁")
    
    class Teacher(Person):
        """教师类（继承自Person）"""
        
        def __init__(self, name, age, subject):
            super().__init__(name, age)
            self.subject = subject
        
        def introduce(self):
            super().introduce()
            print(f"我教{self.subject}")
    
    teacher = Teacher("张老师", 35, "数学")
    teacher.introduce()


# ============================================================================
# 第2课：常用算法 - 排序
# ============================================================================

def lesson2_sorting_algorithms():
    """
    课程目标：
    1. 理解排序算法的原理
    2. 实现冒泡排序和选择排序
    3. 分析算法效率
    """
    print("\n" + "=" * 60)
    print("第2课：常用算法 - 排序")
    print("=" * 60)
    
    # 第一部分：冒泡排序
    print("\n【第一部分：冒泡排序】")
    
    def bubble_sort(arr):
        """冒泡排序算法"""
        n = len(arr)
        comparisons = 0
        swaps = 0
        
        for i in range(n):
            for j in range(0, n - i - 1):
                comparisons += 1
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    swaps += 1
        
        return arr, comparisons, swaps
    
    numbers = [64, 34, 25, 12, 22, 11, 90]
    print(f"原数组：{numbers}")
    
    sorted_arr, comps, swaps = bubble_sort(numbers.copy())
    print(f"排序后：{sorted_arr}")
    print(f"比较次数：{comps}")
    print(f"交换次数：{swaps}")
    
    # 第二部分：选择排序
    print("\n【第二部分：选择排序】")
    
    def selection_sort(arr):
        """选择排序算法"""
        n = len(arr)
        
        for i in range(n):
            min_idx = i
            for j in range(i + 1, n):
                if arr[j] < arr[min_idx]:
                    min_idx = j
            
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            print(f"第{i+1}轮：{arr}")
        
        return arr
    
    numbers = [64, 25, 12, 22, 11]
    print(f"原数组：{numbers}")
    print("排序过程：")
    selection_sort(numbers)
    
    # 第三部分：插入排序
    print("\n【第三部分：插入排序】")
    
    def insertion_sort(arr):
        """插入排序算法"""
        for i in range(1, len(arr)):
            key = arr[i]
            j = i - 1
            
            while j >= 0 and arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1
            
            arr[j + 1] = key
        
        return arr
    
    numbers = [12, 11, 13, 5, 6]
    print(f"原数组：{numbers}")
    sorted_arr = insertion_sort(numbers)
    print(f"排序后：{sorted_arr}")


# ============================================================================
# 第3课：常用算法 - 查找
# ============================================================================

def lesson3_searching_algorithms():
    """
    课程目标：
    1. 理解查找算法的原理
    2. 实现线性查找和二分查找
    3. 比较不同算法的效率
    """
    print("\n" + "=" * 60)
    print("第3课：常用算法 - 查找")
    print("=" * 60)
    
    # 第一部分：线性查找
    print("\n【第一部分：线性查找】")
    
    def linear_search(arr, target):
        """线性查找算法"""
        comparisons = 0
        
        for i in range(len(arr)):
            comparisons += 1
            if arr[i] == target:
                return i, comparisons
        
        return -1, comparisons
    
    numbers = [64, 34, 25, 12, 22, 11, 90]
    target = 22
    
    print(f"数组：{numbers}")
    print(f"查找目标：{target}")
    
    index, comps = linear_search(numbers, target)
    if index != -1:
        print(f"✓ 找到了！位置：{index}，比较次数：{comps}")
    else:
        print(f"✗ 未找到，比较次数：{comps}")
    
    # 第二部分：二分查找
    print("\n【第二部分：二分查找（需要有序数组）】")
    
    def binary_search(arr, target):
        """二分查找算法"""
        left = 0
        right = len(arr) - 1
        comparisons = 0
        
        while left <= right:
            comparisons += 1
            mid = (left + right) // 2
            
            print(f"  查找范围：[{left}, {right}]，中间位置：{mid}，值：{arr[mid]}")
            
            if arr[mid] == target:
                return mid, comparisons
            elif arr[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        
        return -1, comparisons
    
    sorted_numbers = [11, 12, 22, 25, 34, 64, 90]
    target = 25
    
    print(f"有序数组：{sorted_numbers}")
    print(f"查找目标：{target}")
    print("查找过程：")
    
    index, comps = binary_search(sorted_numbers, target)
    if index != -1:
        print(f"✓ 找到了！位置：{index}，比较次数：{comps}")
    else:
        print(f"✗ 未找到，比较次数：{comps}")
    
    # 第三部分：算法效率对比
    print("\n【第三部分：算法效率对比】")
    
    import random
    
    # 生成大数组
    large_array = sorted([random.randint(1, 1000) for _ in range(100)])
    target = large_array[75]
    
    # 线性查找
    _, linear_comps = linear_search(large_array, target)
    
    # 二分查找
    _, binary_comps = binary_search(large_array, target)
    
    print(f"数组大小：{len(large_array)}")
    print(f"线性查找比较次数：{linear_comps}")
    print(f"二分查找比较次数：{binary_comps}")
    print(f"效率提升：{linear_comps / binary_comps:.2f}倍")


# ============================================================================
# 第4课：递归算法
# ============================================================================

def lesson4_recursion():
    """
    课程目标：
    1. 理解递归的概念
    2. 掌握递归函数的编写
    3. 解决经典递归问题
    """
    print("\n" + "=" * 60)
    print("第4课：递归算法")
    print("=" * 60)
    
    # 第一部分：阶乘
    print("\n【第一部分：阶乘】")
    
    def factorial(n):
        """计算n的阶乘"""
        if n == 0 or n == 1:
            return 1
        else:
            return n * factorial(n - 1)
    
    for i in range(1, 6):
        result = factorial(i)
        print(f"{i}! = {result}")
    
    # 第二部分：斐波那契数列
    print("\n【第二部分：斐波那契数列】")
    
    def fibonacci(n):
        """计算斐波那契数列第n项"""
        if n <= 1:
            return n
        else:
            return fibonacci(n - 1) + fibonacci(n - 2)
    
    print("斐波那契数列前10项：")
    fib_sequence = [fibonacci(i) for i in range(10)]
    print(fib_sequence)
    
    # 第三部分：汉诺塔
    print("\n【第三部分：汉诺塔问题】")
    
    def hanoi(n, source, target, auxiliary):
        """汉诺塔递归解法"""
        if n == 1:
            print(f"  移动盘子 1 从 {source} 到 {target}")
            return
        
        hanoi(n - 1, source, auxiliary, target)
        print(f"  移动盘子 {n} 从 {source} 到 {target}")
        hanoi(n - 1, auxiliary, target, source)
    
    n_disks = 3
    print(f"解决{n_disks}个盘子的汉诺塔问题：")
    hanoi(n_disks, 'A', 'C', 'B')


# ============================================================================
# 第5课：数据可视化 - matplotlib入门
# ============================================================================

def lesson5_matplotlib_intro():
    """
    课程目标：
    1. 了解matplotlib库
    2. 绘制基本图表
    3. 数据可视化应用
    
    注意：需要安装matplotlib库
    pip install matplotlib
    """
    print("\n" + "=" * 60)
    print("第5课：数据可视化 - matplotlib入门")
    print("=" * 60)
    
    print("\nmatplotlib绘图示例代码：")
    print("""
import matplotlib.pyplot as plt
import matplotlib
matplotlib.rcParams['font.sans-serif'] = ['SimHei']  # 中文显示
matplotlib.rcParams['axes.unicode_minus'] = False

# 示例1：折线图 - 一周气温变化
days = ['周一', '周二', '周三', '周四', '周五', '周六', '周日']
temps = [22, 24, 23, 25, 27, 26, 24]

plt.figure(figsize=(10, 6))
plt.plot(days, temps, marker='o', linewidth=2, markersize=8)
plt.title('一周气温变化图', fontsize=16)
plt.xlabel('日期', fontsize=12)
plt.ylabel('温度(°C)', fontsize=12)
plt.grid(True, alpha=0.3)
plt.show()

# 示例2：柱状图 - 学生成绩对比
students = ['小明', '小红', '小刚', '小丽', '小华']
scores = [85, 92, 78, 95, 88]

plt.figure(figsize=(10, 6))
bars = plt.bar(students, scores, color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8'])
plt.title('学生成绩对比图', fontsize=16)
plt.xlabel('学生', fontsize=12)
plt.ylabel('成绩', fontsize=12)
plt.ylim(0, 100)

# 在柱子上显示数值
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'{height}',
             ha='center', va='bottom')

plt.show()

# 示例3：饼图 - 时间分配
activities = ['学习', '运动', '娱乐', '睡眠', '其他']
hours = [6, 2, 2, 8, 6]
colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8']

plt.figure(figsize=(8, 8))
plt.pie(hours, labels=activities, colors=colors, autopct='%1.1f%%',
        startangle=90, textprops={'fontsize': 12})
plt.title('一天时间分配', fontsize=16)
plt.axis('equal')
plt.show()

# 示例4：散点图 - 身高体重关系
heights = [150, 155, 160, 165, 170, 175, 180]
weights = [45, 48, 52, 55, 60, 65, 70]

plt.figure(figsize=(10, 6))
plt.scatter(heights, weights, s=100, alpha=0.6, c='#FF6B6B')
plt.title('身高与体重关系', fontsize=16)
plt.xlabel('身高(cm)', fontsize=12)
plt.ylabel('体重(kg)', fontsize=12)
plt.grid(True, alpha=0.3)
plt.show()
""")
    
    print("\n💡 学习提示：")
    print("1. 在本地环境安装matplotlib：pip install matplotlib")
    print("2. 运行上述代码查看图表效果")
    print("3. 尝试修改数据和样式")
    print("4. 探索更多图表类型")


# ============================================================================
# 第6课：综合项目 - 学生成绩分析系统
# ============================================================================

def lesson6_comprehensive_project():
    """
    课程目标：
    1. 综合运用OOP和算法
    2. 实现完整的分析系统
    3. 培养项目开发能力
    """
    print("\n" + "=" * 60)
    print("第6课：综合项目 - 学生成绩分析系统")
    print("=" * 60)
    
    class GradeAnalyzer:
        """成绩分析系统"""
        
        def __init__(self):
            self.students = []
        
        def add_student(self, name, scores):
            """添加学生"""
            student = {
                "name": name,
                "scores": scores,
                "average": sum(scores.values()) / len(scores),
                "total": sum(scores.values())
            }
            self.students.append(student)
        
        def sort_by_average(self, reverse=True):
            """按平均分排序"""
            self.students.sort(key=lambda s: s["average"], reverse=reverse)
        
        def get_rank(self, name):
            """获取学生排名"""
            self.sort_by_average()
            for i, student in enumerate(self.students, 1):
                if student["name"] == name:
                    return i
            return -1
        
        def get_statistics(self):
            """获取统计信息"""
            if not self.students:
                return None
            
            averages = [s["average"] for s in self.students]
            
            return {
                "count": len(self.students),
                "max": max(averages),
                "min": min(averages),
                "avg": sum(averages) / len(averages),
                "median": sorted(averages)[len(averages) // 2]
            }
        
        def display_report(self):
            """显示分析报告"""
            print("\n" + "=" * 70)
            print("成绩分析报告")
            print("=" * 70)
            
            # 排序
            self.sort_by_average()
            
            # 显示成绩表
            print(f"\n{'排名':<6} {'姓名':<8} {'语文':<6} {'数学':<6} "
                  f"{'英语':<6} {'总分':<6} {'平均分':<8}")
            print("-" * 70)
            
            for i, s in enumerate(self.students, 1):
                print(f"{i:<6} {s['name']:<8} {s['scores']['语文']:<6} "
                      f"{s['scores']['数学']:<6} {s['scores']['英语']:<6} "
                      f"{s['total']:<6} {s['average']:<8.2f}")
            
            # 统计信息
            stats = self.get_statistics()
            print(f"\n统计信息：")
            print(f"  学生总数：{stats['count']}")
            print(f"  最高平均分：{stats['max']:.2f}")
            print(f"  最低平均分：{stats['min']:.2f}")
            print(f"  班级平均分：{stats['avg']:.2f}")
            print(f"  中位数：{stats['median']:.2f}")
            
            # 各科平均分
            print(f"\n各科平均分：")
            subjects = ['语文', '数学', '英语']
            for subject in subjects:
                avg = sum(s['scores'][subject] for s in self.students) / len(self.students)
                print(f"  {subject}：{avg:.2f}分")
    
    # 演示系统
    print("\n【系统演示】")
    
    analyzer = GradeAnalyzer()
    
    # 添加学生数据
    analyzer.add_student("小明", {"语文": 95, "数学": 92, "英语": 88})
    analyzer.add_student("小红", {"语文": 88, "数学": 95, "英语": 90})
    analyzer.add_student("小刚", {"语文": 78, "数学": 85, "英语": 82})
    analyzer.add_student("小丽", {"语文": 92, "数学": 90, "英语": 94})
    analyzer.add_student("小华", {"语文": 85, "数学": 88, "英语": 87})
    
    # 显示报告
    analyzer.display_report()
    
    # 查询排名
    print(f"\n小红的排名：第{analyzer.get_rank('小红')}名")


# ============================================================================
# 主程序
# ============================================================================

def main():
    """运行所有七年级课程示例"""
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 15 + "七年级 Python 课程示例" + " " * 15 + "║")
    print("║" + " " * 10 + "巴彦淖尔市中小学AI通识课程" + " " * 10 + "║")
    print("╚" + "=" * 58 + "╝")
    
    # 运行所有课程
    lesson1_oop_basics()
    lesson2_sorting_algorithms()
    lesson3_searching_algorithms()
    lesson4_recursion()
    lesson5_matplotlib_intro()
    lesson6_comprehensive_project()
    
    print("\n" + "=" * 60)
    print("🎉 所有课程示例运行完成！")
    print("=" * 60)
    print("\n💡 学习建议：")
    print("1. 深入理解面向对象编程思想")
    print("2. 掌握常用算法的原理和实现")
    print("3. 学会分析算法效率")
    print("4. 多做综合项目练习")
    print("\n祝你学习愉快！🚀")


if __name__ == "__main__":
    main()
