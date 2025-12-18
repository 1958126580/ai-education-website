"""
八年级 - 机器学习入门
完整代码示例集

本文件包含八年级所有课程的Python代码示例
重点：机器学习基础、监督学习、模型评估

作者：巴彦淖尔市AI教育项目组
适用年级：八年级（13-14岁）

注意：部分代码需要安装scikit-learn库
pip install scikit-learn numpy pandas matplotlib
"""

import random
import math

# ============================================================================
# 第1课：机器学习概述
# ============================================================================

def lesson1_ml_introduction():
    """
    课程目标：
    1. 理解机器学习的基本概念
    2. 了解机器学习的分类
    3. 认识机器学习的应用场景
    """
    print("=" * 60)
    print("第1课：机器学习概述")
    print("=" * 60)
    
    print("\n【什么是机器学习？】")
    print("机器学习是让计算机通过数据学习规律，从而做出预测或决策的技术。")
    
    print("\n【机器学习的类型】")
    print("1. 监督学习：从标记的数据中学习")
    print("   - 分类：判断类别（如：垃圾邮件识别）")
    print("   - 回归：预测数值（如：房价预测）")
    print("\n2. 无监督学习：从未标记的数据中发现模式")
    print("   - 聚类：将相似的数据分组")
    print("\n3. 强化学习：通过试错学习最优策略")
    
    print("\n【简单示例：手工实现K近邻分类】")
    
    # 训练数据：[身高(cm), 体重(kg), 性别(0=女, 1=男)]
    training_data = [
        [160, 50, 0],  # 女
        [165, 55, 0],  # 女
        [155, 48, 0],  # 女
        [175, 70, 1],  # 男
        [180, 75, 1],  # 男
        [170, 68, 1],  # 男
    ]
    
    def euclidean_distance(point1, point2):
        """计算欧氏距离"""
        return math.sqrt((point1[0] - point2[0])**2 + (point1[1] - point2[1])**2)
    
    def knn_predict(train_data, test_point, k=3):
        """K近邻预测"""
        # 计算距离
        distances = []
        for data in train_data:
            dist = euclidean_distance(test_point, data[:2])
            distances.append((dist, data[2]))
        
        # 排序并取前k个
        distances.sort()
        k_nearest = distances[:k]
        
        # 投票
        votes = [label for _, label in k_nearest]
        prediction = max(set(votes), key=votes.count)
        
        return prediction, k_nearest
    
    # 测试
    test_person = [168, 60]  # 身高168cm，体重60kg
    prediction, neighbors = knn_predict(training_data, test_person, k=3)
    
    print(f"\n测试数据：身高{test_person[0]}cm，体重{test_person[1]}kg")
    print(f"最近的3个邻居：")
    for dist, label in neighbors:
        gender = "女" if label == 0 else "男"
        print(f"  距离：{dist:.2f}，性别：{gender}")
    print(f"预测结果：{'女' if prediction == 0 else '男'}")


# ============================================================================
# 第2课：线性回归详解
# ============================================================================

def lesson2_linear_regression():
    """
    课程目标：
    1. 深入理解线性回归原理
    2. 手工实现线性回归
    3. 学会模型评估
    """
    print("\n" + "=" * 60)
    print("第2课：线性回归详解")
    print("=" * 60)
    
    # 第一部分：数据准备
    print("\n【第一部分：数据准备】")
    
    # 模拟数据：房屋面积(平方米) -> 价格(万元)
    # 真实关系：价格 ≈ 2 * 面积 + 10 + 噪声
    areas = [50, 60, 70, 80, 90, 100, 110, 120, 130, 140]
    prices = [110, 130, 150, 170, 190, 210, 230, 250, 270, 290]
    
    print("训练数据：")
    print(f"{'面积(m²)':<12} {'价格(万元)':<12}")
    print("-" * 24)
    for area, price in zip(areas, prices):
        print(f"{area:<12} {price:<12}")
    
    # 第二部分：训练模型
    print("\n【第二部分：训练模型（最小二乘法）】")
    
    def train_linear_regression(X, y):
        """训练线性回归模型"""
        n = len(X)
        
        # 计算均值
        mean_x = sum(X) / n
        mean_y = sum(y) / n
        
        # 计算斜率和截距
        numerator = sum((X[i] - mean_x) * (y[i] - mean_y) for i in range(n))
        denominator = sum((X[i] - mean_x) ** 2 for i in range(n))
        
        slope = numerator / denominator
        intercept = mean_y - slope * mean_x
        
        return slope, intercept
    
    slope, intercept = train_linear_regression(areas, prices)
    
    print(f"训练完成！")
    print(f"模型参数：")
    print(f"  斜率(w)：{slope:.4f}")
    print(f"  截距(b)：{intercept:.4f}")
    print(f"模型方程：价格 = {slope:.4f} × 面积 + {intercept:.4f}")
    
    # 第三部分：预测
    print("\n【第三部分：预测】")
    
    def predict(x, slope, intercept):
        """预测函数"""
        return slope * x + intercept
    
    test_areas = [75, 95, 125]
    print("预测结果：")
    print(f"{'面积(m²)':<12} {'预测价格(万元)':<15}")
    print("-" * 27)
    for area in test_areas:
        predicted_price = predict(area, slope, intercept)
        print(f"{area:<12} {predicted_price:<15.2f}")
    
    # 第四部分：模型评估
    print("\n【第四部分：模型评估】")
    
    def calculate_metrics(X, y_true, slope, intercept):
        """计算评估指标"""
        n = len(X)
        y_pred = [predict(x, slope, intercept) for x in X]
        
        # 均方误差 (MSE)
        mse = sum((y_true[i] - y_pred[i]) ** 2 for i in range(n)) / n
        
        # 均方根误差 (RMSE)
        rmse = math.sqrt(mse)
        
        # 平均绝对误差 (MAE)
        mae = sum(abs(y_true[i] - y_pred[i]) for i in range(n)) / n
        
        # R² 分数
        ss_total = sum((y_true[i] - sum(y_true)/n) ** 2 for i in range(n))
        ss_residual = sum((y_true[i] - y_pred[i]) ** 2 for i in range(n))
        r2 = 1 - (ss_residual / ss_total)
        
        return {"MSE": mse, "RMSE": rmse, "MAE": mae, "R²": r2}
    
    metrics = calculate_metrics(areas, prices, slope, intercept)
    
    print("评估指标：")
    print(f"  均方误差(MSE)：{metrics['MSE']:.4f}")
    print(f"  均方根误差(RMSE)：{metrics['RMSE']:.4f}")
    print(f"  平均绝对误差(MAE)：{metrics['MAE']:.4f}")
    print(f"  R²分数：{metrics['R²']:.4f}")
    print(f"\n💡 R²越接近1，模型拟合效果越好")


# ============================================================================
# 第3课：逻辑回归与分类
# ============================================================================

def lesson3_logistic_regression():
    """
    课程目标：
    1. 理解分类问题
    2. 学习逻辑回归原理
    3. 实现简单的二分类
    """
    print("\n" + "=" * 60)
    print("第3课：逻辑回归与分类")
    print("=" * 60)
    
    print("\n【问题：根据学习时间预测考试是否及格】")
    
    # 训练数据：[学习时间(小时), 是否及格(0=不及格, 1=及格)]
    training_data = [
        (1, 0), (2, 0), (3, 0), (4, 1), (5, 1),
        (6, 1), (7, 1), (8, 1), (9, 1), (10, 1)
    ]
    
    print("\n训练数据：")
    print(f"{'学习时间(h)':<15} {'是否及格':<10}")
    print("-" * 25)
    for hours, passed in training_data:
        status = "及格" if passed == 1 else "不及格"
        print(f"{hours:<15} {status:<10}")
    
    # Sigmoid函数
    def sigmoid(x):
        """Sigmoid激活函数"""
        return 1 / (1 + math.exp(-x))
    
    # 简化的逻辑回归（使用固定参数）
    def logistic_predict(hours, threshold=0.5):
        """逻辑回归预测"""
        # 简化模型：z = 1.5 * hours - 5
        z = 1.5 * hours - 5
        probability = sigmoid(z)
        prediction = 1 if probability >= threshold else 0
        return prediction, probability
    
    print("\n【预测结果】")
    test_hours = [2.5, 4.5, 6.5, 8.5]
    
    print(f"{'学习时间(h)':<15} {'及格概率':<12} {'预测结果':<10}")
    print("-" * 37)
    for hours in test_hours:
        pred, prob = logistic_predict(hours)
        result = "及格" if pred == 1 else "不及格"
        print(f"{hours:<15} {prob:<12.2%} {result:<10}")
    
    print("\n💡 概率 ≥ 50% 预测为及格，< 50% 预测为不及格")


# ============================================================================
# 第4课：决策树基础
# ============================================================================

def lesson4_decision_tree():
    """
    课程目标：
    1. 理解决策树原理
    2. 学会构建简单决策树
    3. 应用决策树进行分类
    """
    print("\n" + "=" * 60)
    print("第4课：决策树基础")
    print("=" * 60)
    
    print("\n【问题：根据天气情况决定是否出去玩】")
    
    # 训练数据
    data = [
        {"天气": "晴", "温度": "热", "湿度": "高", "出去玩": "否"},
        {"天气": "晴", "温度": "热", "湿度": "高", "出去玩": "否"},
        {"天气": "阴", "温度": "热", "湿度": "高", "出去玩": "是"},
        {"天气": "雨", "温度": "温和", "湿度": "高", "出去玩": "是"},
        {"天气": "雨", "温度": "凉", "湿度": "正常", "出去玩": "是"},
        {"天气": "雨", "温度": "凉", "湿度": "正常", "出去玩": "否"},
        {"天气": "阴", "温度": "凉", "湿度": "正常", "出去玩": "是"},
        {"天气": "晴", "温度": "温和", "湿度": "高", "出去玩": "否"},
        {"天气": "晴", "温度": "凉", "湿度": "正常", "出去玩": "是"},
        {"天气": "雨", "温度": "温和", "湿度": "正常", "出去玩": "是"},
    ]
    
    print("训练数据：")
    print(f"{'天气':<8} {'温度':<8} {'湿度':<8} {'出去玩':<8}")
    print("-" * 32)
    for d in data[:5]:  # 只显示前5条
        print(f"{d['天气']:<8} {d['温度']:<8} {d['湿度']:<8} {d['出去玩']:<8}")
    print("...")
    
    # 简化的决策树（规则based）
    def decision_tree_predict(weather, temp, humidity):
        """决策树预测"""
        if weather == "晴":
            if humidity == "高":
                return "否"
            else:
                return "是"
        elif weather == "阴":
            return "是"
        else:  # 雨天
            if temp == "温和" or temp == "凉":
                return "是"
            else:
                return "否"
    
    print("\n【决策树结构】")
    print("""
    天气？
    ├─ 晴
    │  └─ 湿度？
    │     ├─ 高 → 否
    │     └─ 正常 → 是
    ├─ 阴 → 是
    └─ 雨
       └─ 温度？
          ├─ 热 → 否
          └─ 温和/凉 → 是
    """)
    
    print("\n【预测示例】")
    test_cases = [
        ("晴", "热", "高"),
        ("阴", "温和", "正常"),
        ("雨", "凉", "正常"),
    ]
    
    for weather, temp, humidity in test_cases:
        prediction = decision_tree_predict(weather, temp, humidity)
        print(f"天气:{weather}, 温度:{temp}, 湿度:{humidity} → {prediction}")


# ============================================================================
# 第5课：模型评估与交叉验证
# ============================================================================

def lesson5_model_evaluation():
    """
    课程目标：
    1. 理解模型评估的重要性
    2. 学习混淆矩阵
    3. 掌握准确率、精确率、召回率
    """
    print("\n" + "=" * 60)
    print("第5课：模型评估与交叉验证")
    print("=" * 60)
    
    print("\n【分类模型评估】")
    
    # 模拟预测结果
    y_true = [1, 0, 1, 1, 0, 1, 0, 0, 1, 1]  # 真实标签
    y_pred = [1, 0, 1, 0, 0, 1, 1, 0, 1, 1]  # 预测标签
    
    def calculate_confusion_matrix(y_true, y_pred):
        """计算混淆矩阵"""
        tp = sum(1 for i in range(len(y_true)) if y_true[i] == 1 and y_pred[i] == 1)
        tn = sum(1 for i in range(len(y_true)) if y_true[i] == 0 and y_pred[i] == 0)
        fp = sum(1 for i in range(len(y_true)) if y_true[i] == 0 and y_pred[i] == 1)
        fn = sum(1 for i in range(len(y_true)) if y_true[i] == 1 and y_pred[i] == 0)
        
        return {"TP": tp, "TN": tn, "FP": fp, "FN": fn}
    
    cm = calculate_confusion_matrix(y_true, y_pred)
    
    print("混淆矩阵：")
    print(f"              预测为正类    预测为负类")
    print(f"实际为正类      {cm['TP']:<10}  {cm['FN']:<10}")
    print(f"实际为负类      {cm['FP']:<10}  {cm['TN']:<10}")
    
    # 计算评估指标
    accuracy = (cm['TP'] + cm['TN']) / (cm['TP'] + cm['TN'] + cm['FP'] + cm['FN'])
    precision = cm['TP'] / (cm['TP'] + cm['FP']) if (cm['TP'] + cm['FP']) > 0 else 0
    recall = cm['TP'] / (cm['TP'] + cm['FN']) if (cm['TP'] + cm['FN']) > 0 else 0
    f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
    
    print(f"\n评估指标：")
    print(f"  准确率(Accuracy)：{accuracy:.2%}")
    print(f"  精确率(Precision)：{precision:.2%}")
    print(f"  召回率(Recall)：{recall:.2%}")
    print(f"  F1分数：{f1:.4f}")
    
    print(f"\n💡 指标说明：")
    print(f"  准确率：预测正确的比例")
    print(f"  精确率：预测为正类中真正为正类的比例")
    print(f"  召回率：实际为正类中被正确预测的比例")


# ============================================================================
# 第6课：使用scikit-learn库
# ============================================================================

def lesson6_sklearn_intro():
    """
    课程目标：
    1. 了解scikit-learn库
    2. 使用sklearn实现机器学习
    3. 完整的机器学习流程
    
    注意：需要安装scikit-learn
    """
    print("\n" + "=" * 60)
    print("第6课：使用scikit-learn库")
    print("=" * 60)
    
    print("\nscikit-learn示例代码：")
    print("""
# 安装库
# pip install scikit-learn numpy pandas matplotlib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report
import numpy as np

# ===== 示例1：线性回归 =====
print("=" * 50)
print("示例1：线性回归 - 房价预测")
print("=" * 50)

# 准备数据
X = np.array([[50], [60], [70], [80], [90], [100], [110], [120]])
y = np.array([110, 130, 150, 170, 190, 210, 230, 250])

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 创建并训练模型
model = LinearRegression()
model.fit(X_train, y_train)

# 预测
predictions = model.predict(X_test)

print(f"模型参数：")
print(f"  斜率：{model.coef_[0]:.4f}")
print(f"  截距：{model.intercept_:.4f}")
print(f"\\n测试集预测：")
for i, (area, pred) in enumerate(zip(X_test, predictions)):
    print(f"  面积{area[0]}m² → 预测价格{pred:.2f}万元")

# ===== 示例2：分类 - 鸢尾花数据集 =====
print("\\n" + "=" * 50)
print("示例2：分类 - 鸢尾花数据集")
print("=" * 50)

from sklearn.datasets import load_iris

# 加载数据
iris = load_iris()
X, y = iris.data, iris.target

# 划分数据集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# 决策树分类器
clf = DecisionTreeClassifier(max_depth=3, random_state=42)
clf.fit(X_train, y_train)

# 预测
y_pred = clf.predict(X_test)

# 评估
accuracy = accuracy_score(y_test, y_pred)
print(f"准确率：{accuracy:.2%}")
print(f"\\n分类报告：")
print(classification_report(y_test, y_pred, target_names=iris.target_names))

# ===== 示例3：完整的机器学习流程 =====
print("\\n" + "=" * 50)
print("示例3：完整的机器学习流程")
print("=" * 50)

from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import cross_val_score

# 1. 数据预处理
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 2. 模型训练
model = LogisticRegression(max_iter=200)
model.fit(X_scaled, y)

# 3. 交叉验证
scores = cross_val_score(model, X_scaled, y, cv=5)
print(f"交叉验证分数：{scores}")
print(f"平均准确率：{scores.mean():.2%}")
print(f"标准差：{scores.std():.4f}")
""")
    
    print("\n💡 学习提示：")
    print("1. 在本地环境安装scikit-learn")
    print("2. 运行上述代码学习完整流程")
    print("3. 尝试不同的模型和参数")
    print("4. 探索更多sklearn功能")


# ============================================================================
# 主程序
# ============================================================================

def main():
    """运行所有八年级课程示例"""
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 15 + "八年级 Python 课程示例" + " " * 15 + "║")
    print("║" + " " * 10 + "巴彦淖尔市中小学AI通识课程" + " " * 10 + "║")
    print("╚" + "=" * 58 + "╝")
    
    # 运行所有课程
    lesson1_ml_introduction()
    lesson2_linear_regression()
    lesson3_logistic_regression()
    lesson4_decision_tree()
    lesson5_model_evaluation()
    lesson6_sklearn_intro()
    
    print("\n" + "=" * 60)
    print("🎉 所有课程示例运行完成！")
    print("=" * 60)
    print("\n💡 学习建议：")
    print("1. 理解机器学习的基本概念和流程")
    print("2. 掌握常用机器学习算法原理")
    print("3. 学会使用scikit-learn库")
    print("4. 多做实际项目练习")
    print("\n祝你学习愉快！🚀")


if __name__ == "__main__":
    main()
