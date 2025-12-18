"""
六年级 - 数据处理与分析
完整代码示例集

本文件包含六年级所有课程的Python代码示例
重点：数据结构、文件操作、数据分析、可视化

作者：巴彦淖尔市AI教育项目组
适用年级：六年级（11-12岁）
"""

# ============================================================================
# 第1课：文件读写操作
# ============================================================================

def lesson1_file_operations():
    """
    课程目标：
    1. 理解文件操作的概念
    2. 学会读取和写入文本文件
    3. 掌握文件的不同打开模式
    """
    print("=" * 60)
    print("第1课：文件读写操作")
    print("=" * 60)
    
    # 第一部分：写入文件
    print("\n【第一部分：写入文件】")
    
    # 创建并写入文件
    filename = "student_info.txt"
    
    with open(filename, 'w', encoding='utf-8') as file:
        file.write("学生信息记录\n")
        file.write("=" * 30 + "\n")
        file.write("姓名：小明\n")
        file.write("年级：六年级\n")
        file.write("爱好：编程、阅读\n")
    
    print(f"✓ 已创建文件：{filename}")
    
    # 第二部分：读取文件
    print("\n【第二部分：读取文件】")
    
    with open(filename, 'r', encoding='utf-8') as file:
        content = file.read()
        print("文件内容：")
        print(content)
    
    # 第三部分：逐行读取
    print("\n【第三部分：逐行读取】")
    
    with open(filename, 'r', encoding='utf-8') as file:
        lines = file.readlines()
        print(f"文件共有 {len(lines)} 行")
        for i, line in enumerate(lines, 1):
            print(f"第{i}行：{line.strip()}")
    
    # 第四部分：追加内容
    print("\n【第四部分：追加内容】")
    
    with open(filename, 'a', encoding='utf-8') as file:
        file.write("\n更新时间：2024年\n")
        file.write("备注：优秀学生\n")
    
    print("✓ 已追加内容到文件")


# ============================================================================
# 第2课：数据统计与分析
# ============================================================================

def lesson2_data_analysis():
    """
    课程目标：
    1. 掌握数据的统计方法
    2. 学会数据分组和汇总
    3. 进行简单的数据分析
    """
    print("\n" + "=" * 60)
    print("第2课：数据统计与分析")
    print("=" * 60)
    
    # 第一部分：基础统计
    print("\n【第一部分：基础统计】")
    
    scores = [85, 92, 78, 95, 88, 76, 90, 82, 94, 87]
    
    print(f"成绩数据：{scores}")
    print(f"总人数：{len(scores)}")
    print(f"最高分：{max(scores)}")
    print(f"最低分：{min(scores)}")
    print(f"总分：{sum(scores)}")
    print(f"平均分：{sum(scores) / len(scores):.2f}")
    
    # 计算中位数
    sorted_scores = sorted(scores)
    n = len(sorted_scores)
    if n % 2 == 0:
        median = (sorted_scores[n//2-1] + sorted_scores[n//2]) / 2
    else:
        median = sorted_scores[n//2]
    print(f"中位数：{median}")
    
    # 第二部分：数据分组统计
    print("\n【第二部分：数据分组统计】")
    
    def get_grade(score):
        """根据分数返回等级"""
        if score >= 90:
            return "优秀"
        elif score >= 80:
            return "良好"
        elif score >= 70:
            return "中等"
        elif score >= 60:
            return "及格"
        else:
            return "不及格"
    
    # 统计各等级人数
    grade_count = {}
    for score in scores:
        grade = get_grade(score)
        grade_count[grade] = grade_count.get(grade, 0) + 1
    
    print("成绩等级分布：")
    for grade, count in sorted(grade_count.items()):
        percentage = (count / len(scores)) * 100
        bar = "█" * count
        print(f"  {grade:>4}：{bar} {count}人 ({percentage:.1f}%)")
    
    # 第三部分：多维数据分析
    print("\n【第三部分：多维数据分析】")
    
    students = [
        {"name": "小明", "chinese": 85, "math": 92, "english": 88},
        {"name": "小红", "chinese": 92, "math": 88, "english": 90},
        {"name": "小刚", "chinese": 78, "math": 95, "english": 82},
        {"name": "小丽", "chinese": 95, "math": 90, "english": 94},
        {"name": "小华", "chinese": 88, "math": 85, "english": 87}
    ]
    
    print("学生成绩分析表：")
    print(f"{'姓名':<8} {'语文':<6} {'数学':<6} {'英语':<6} {'总分':<6} {'平均分':<8}")
    print("-" * 50)
    
    for student in students:
        total = student["chinese"] + student["math"] + student["english"]
        average = total / 3
        print(f"{student['name']:<8} {student['chinese']:<6} "
              f"{student['math']:<6} {student['english']:<6} "
              f"{total:<6} {average:<8.2f}")
    
    # 计算各科平均分
    print("\n各科平均分：")
    subjects = ["chinese", "math", "english"]
    subject_names = {"chinese": "语文", "math": "数学", "english": "英语"}
    
    for subject in subjects:
        avg = sum(s[subject] for s in students) / len(students)
        print(f"  {subject_names[subject]}：{avg:.2f}分")


# ============================================================================
# 第3课：数据可视化（文本版）
# ============================================================================

def lesson3_text_visualization():
    """
    课程目标：
    1. 学会用文本绘制图表
    2. 理解数据可视化的重要性
    3. 创建简单的统计图
    """
    print("\n" + "=" * 60)
    print("第3课：数据可视化（文本版）")
    print("=" * 60)
    
    # 第一部分：柱状图
    print("\n【第一部分：柱状图】")
    
    fruits = ["苹果", "香蕉", "橙子", "葡萄", "西瓜"]
    sales = [45, 32, 28, 15, 20]
    
    print("水果销量统计图：")
    print("-" * 40)
    
    max_sales = max(sales)
    for fruit, sale in zip(fruits, sales):
        bar_length = int((sale / max_sales) * 30)
        bar = "█" * bar_length
        print(f"{fruit:>4} | {bar} {sale}")
    
    print("-" * 40)
    print(f"总销量：{sum(sales)}")
    
    # 第二部分：饼图（文本版）
    print("\n【第二部分：饼图（文本版）】")
    
    total = sum(sales)
    print("销量占比：")
    
    for fruit, sale in zip(fruits, sales):
        percentage = (sale / total) * 100
        blocks = int(percentage / 5)
        bar = "●" * blocks
        print(f"{fruit:>4}：{bar} {percentage:.1f}%")
    
    # 第三部分：折线图
    print("\n【第三部分：折线图 - 一周气温变化】")
    
    days = ["周一", "周二", "周三", "周四", "周五", "周六", "周日"]
    temps = [22, 24, 23, 25, 27, 26, 24]
    
    print("一周气温变化图：")
    print("-" * 50)
    
    # 绘制Y轴刻度和数据点
    max_temp = max(temps)
    min_temp = min(temps)
    
    for temp_level in range(max_temp, min_temp - 1, -1):
        line = f"{temp_level:2d}°C |"
        for temp in temps:
            if temp == temp_level:
                line += " ● "
            elif temp > temp_level:
                line += " | "
            else:
                line += "   "
        print(line)
    
    print("     +" + "-" * (len(days) * 3))
    print("      " + "  ".join(days))
    
    # 第四部分：数据对比图
    print("\n【第四部分：数据对比图 - 班级成绩对比】")
    
    classes = ["一班", "二班", "三班", "四班"]
    averages = [85.5, 88.2, 82.7, 90.1]
    
    print("各班平均分对比：")
    print("-" * 50)
    
    for class_name, avg in zip(classes, averages):
        bar_length = int(avg / 2)
        bar = "▓" * bar_length
        print(f"{class_name} | {bar} {avg:.1f}分")
    
    best_class = classes[averages.index(max(averages))]
    print(f"\n🏆 最高分班级：{best_class} ({max(averages):.1f}分)")


# ============================================================================
# 第4课：CSV文件处理
# ============================================================================

def lesson4_csv_processing():
    """
    课程目标：
    1. 了解CSV文件格式
    2. 学会读写CSV文件
    3. 处理表格数据
    """
    print("\n" + "=" * 60)
    print("第4课：CSV文件处理")
    print("=" * 60)
    
    import csv
    
    # 第一部分：创建CSV文件
    print("\n【第一部分：创建CSV文件】")
    
    filename = "students.csv"
    
    # 准备数据
    students_data = [
        ["姓名", "年龄", "班级", "成绩"],
        ["小明", "12", "六年级一班", "92"],
        ["小红", "11", "六年级一班", "88"],
        ["小刚", "12", "六年级二班", "85"],
        ["小丽", "11", "六年级二班", "95"],
        ["小华", "12", "六年级一班", "90"]
    ]
    
    # 写入CSV文件
    with open(filename, 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerows(students_data)
    
    print(f"✓ 已创建CSV文件：{filename}")
    
    # 第二部分：读取CSV文件
    print("\n【第二部分：读取CSV文件】")
    
    with open(filename, 'r', encoding='utf-8') as file:
        reader = csv.reader(file)
        print("CSV文件内容：")
        for row in reader:
            print("  " + " | ".join(row))
    
    # 第三部分：数据分析
    print("\n【第三部分：数据分析】")
    
    with open(filename, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        students = list(reader)
    
    # 计算平均成绩
    total_score = sum(int(s["成绩"]) for s in students)
    avg_score = total_score / len(students)
    print(f"班级平均分：{avg_score:.2f}")
    
    # 找出最高分学生
    best_student = max(students, key=lambda s: int(s["成绩"]))
    print(f"最高分学生：{best_student['姓名']} ({best_student['成绩']}分)")
    
    # 按班级统计
    print("\n按班级统计：")
    class_stats = {}
    for student in students:
        class_name = student["班级"]
        score = int(student["成绩"])
        
        if class_name not in class_stats:
            class_stats[class_name] = []
        class_stats[class_name].append(score)
    
    for class_name, scores in class_stats.items():
        avg = sum(scores) / len(scores)
        print(f"  {class_name}：平均分 {avg:.2f}，共{len(scores)}人")


# ============================================================================
# 第5课：综合项目 - 学生成绩管理系统
# ============================================================================

def lesson5_grade_management_system():
    """
    课程目标：
    1. 综合运用文件操作和数据处理
    2. 实现完整的管理系统
    3. 培养系统设计思维
    """
    print("\n" + "=" * 60)
    print("第5课：综合项目 - 学生成绩管理系统")
    print("=" * 60)
    
    class GradeManager:
        """成绩管理系统类"""
        
        def __init__(self):
            self.students = []
        
        def add_student(self, name, chinese, math, english):
            """添加学生成绩"""
            student = {
                "name": name,
                "chinese": chinese,
                "math": math,
                "english": english,
                "total": chinese + math + english,
                "average": (chinese + math + english) / 3
            }
            self.students.append(student)
            print(f"✓ 已添加学生：{name}")
        
        def display_all(self):
            """显示所有学生成绩"""
            if not self.students:
                print("暂无学生数据")
                return
            
            print("\n" + "=" * 70)
            print("学生成绩表")
            print("=" * 70)
            print(f"{'姓名':<8} {'语文':<6} {'数学':<6} {'英语':<6} "
                  f"{'总分':<6} {'平均分':<8} {'等级':<6}")
            print("-" * 70)
            
            for s in self.students:
                grade = self.get_grade(s["average"])
                print(f"{s['name']:<8} {s['chinese']:<6} {s['math']:<6} "
                      f"{s['english']:<6} {s['total']:<6} "
                      f"{s['average']:<8.2f} {grade:<6}")
        
        def get_grade(self, score):
            """根据分数返回等级"""
            if score >= 90:
                return "优秀"
            elif score >= 80:
                return "良好"
            elif score >= 70:
                return "中等"
            elif score >= 60:
                return "及格"
            else:
                return "不及格"
        
        def get_statistics(self):
            """获取统计信息"""
            if not self.students:
                print("暂无数据")
                return
            
            print("\n" + "=" * 50)
            print("统计信息")
            print("=" * 50)
            
            # 总体统计
            all_averages = [s["average"] for s in self.students]
            print(f"学生总数：{len(self.students)}")
            print(f"班级平均分：{sum(all_averages) / len(all_averages):.2f}")
            print(f"最高平均分：{max(all_averages):.2f}")
            print(f"最低平均分：{min(all_averages):.2f}")
            
            # 各科统计
            print("\n各科平均分：")
            subjects = ["chinese", "math", "english"]
            names = {"chinese": "语文", "math": "数学", "english": "英语"}
            
            for subject in subjects:
                avg = sum(s[subject] for s in self.students) / len(self.students)
                print(f"  {names[subject]}：{avg:.2f}分")
            
            # 等级分布
            print("\n等级分布：")
            grade_count = {}
            for s in self.students:
                grade = self.get_grade(s["average"])
                grade_count[grade] = grade_count.get(grade, 0) + 1
            
            for grade, count in sorted(grade_count.items()):
                percentage = (count / len(self.students)) * 100
                print(f"  {grade}：{count}人 ({percentage:.1f}%)")
        
        def find_top_students(self, n=3):
            """找出前N名学生"""
            if not self.students:
                print("暂无数据")
                return
            
            sorted_students = sorted(self.students, 
                                    key=lambda s: s["average"], 
                                    reverse=True)
            
            print(f"\n🏆 前{n}名学生：")
            for i, s in enumerate(sorted_students[:n], 1):
                print(f"  第{i}名：{s['name']} - 平均分 {s['average']:.2f}")
    
    # 演示系统使用
    print("\n【系统演示】")
    
    manager = GradeManager()
    
    # 添加学生数据
    print("\n1. 添加学生数据：")
    manager.add_student("小明", 95, 92, 88)
    manager.add_student("小红", 88, 95, 90)
    manager.add_student("小刚", 78, 85, 82)
    manager.add_student("小丽", 92, 90, 94)
    manager.add_student("小华", 85, 88, 87)
    
    # 显示所有成绩
    print("\n2. 显示所有成绩：")
    manager.display_all()
    
    # 统计信息
    print("\n3. 统计信息：")
    manager.get_statistics()
    
    # 前三名
    print("\n4. 查找前三名：")
    manager.find_top_students(3)


# ============================================================================
# 主程序
# ============================================================================

def main():
    """运行所有六年级课程示例"""
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 15 + "六年级 Python 课程示例" + " " * 15 + "║")
    print("║" + " " * 10 + "巴彦淖尔市中小学AI通识课程" + " " * 10 + "║")
    print("╚" + "=" * 58 + "╝")
    
    # 运行所有课程
    lesson1_file_operations()
    lesson2_data_analysis()
    lesson3_text_visualization()
    lesson4_csv_processing()
    lesson5_grade_management_system()
    
    print("\n" + "=" * 60)
    print("🎉 所有课程示例运行完成！")
    print("=" * 60)
    print("\n💡 学习建议：")
    print("1. 熟练掌握文件读写操作")
    print("2. 学会数据的统计和分析")
    print("3. 理解数据可视化的重要性")
    print("4. 尝试设计自己的管理系统")
    print("\n祝你学习愉快！🚀")


if __name__ == "__main__":
    main()
