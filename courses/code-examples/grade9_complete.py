"""
九年级 - 深度学习与综合项目
完整代码示例集

本文件包含九年级所有课程的Python代码示例
重点：神经网络、深度学习、图像识别、综合项目

作者：巴彦淖尔市AI教育项目组
适用年级：九年级（14-15岁）

注意：部分代码需要安装额外的库
pip install numpy tensorflow keras pillow matplotlib
"""

import random
import math

# ============================================================================
# 第1课：神经网络基础
# ============================================================================

def lesson1_neural_network_basics():
    """
    课程目标：
    1. 理解神经网络的基本概念
    2. 了解神经元和层的结构
    3. 学习前向传播过程
    """
    print("=" * 60)
    print("第1课：神经网络基础")
    print("=" * 60)
    
    print("\n【什么是神经网络？】")
    print("神经网络是模仿人脑神经元结构的计算模型")
    print("由输入层、隐藏层和输出层组成")
    
    print("\n【简单神经元实现】")
    
    class Neuron:
        """简单神经元类"""
        
        def __init__(self, num_inputs):
            # 随机初始化权重和偏置
            self.weights = [random.uniform(-1, 1) for _ in range(num_inputs)]
            self.bias = random.uniform(-1, 1)
        
        def sigmoid(self, x):
            """Sigmoid激活函数"""
            return 1 / (1 + math.exp(-x))
        
        def forward(self, inputs):
            """前向传播"""
            # 计算加权和
            total = sum(w * x for w, x in zip(self.weights, inputs))
            total += self.bias
            
            # 应用激活函数
            output = self.sigmoid(total)
            return output
    
    # 创建一个神经元
    neuron = Neuron(num_inputs=2)
    
    print(f"神经元权重：{[f'{w:.4f}' for w in neuron.weights]}")
    print(f"神经元偏置：{neuron.bias:.4f}")
    
    # 测试
    test_inputs = [0.5, 0.8]
    output = neuron.forward(test_inputs)
    print(f"\n输入：{test_inputs}")
    print(f"输出：{output:.4f}")
    
    print("\n【简单神经网络】")
    
    class SimpleNeuralNetwork:
        """简单的两层神经网络"""
        
        def __init__(self, input_size, hidden_size, output_size):
            # 隐藏层
            self.hidden_layer = [Neuron(input_size) for _ in range(hidden_size)]
            # 输出层
            self.output_layer = [Neuron(hidden_size) for _ in range(output_size)]
        
        def forward(self, inputs):
            """前向传播"""
            # 隐藏层输出
            hidden_outputs = [neuron.forward(inputs) for neuron in self.hidden_layer]
            
            # 输出层输出
            final_outputs = [neuron.forward(hidden_outputs) for neuron in self.output_layer]
            
            return final_outputs
    
    # 创建网络：2个输入，3个隐藏神经元，1个输出
    nn = SimpleNeuralNetwork(input_size=2, hidden_size=3, output_size=1)
    
    test_data = [[0, 0], [0, 1], [1, 0], [1, 1]]
    print("\n测试神经网络：")
    for inputs in test_data:
        outputs = nn.forward(inputs)
        print(f"输入：{inputs} → 输出：{outputs[0]:.4f}")


# ============================================================================
# 第2课：反向传播与训练
# ============================================================================

def lesson2_backpropagation():
    """
    课程目标：
    1. 理解反向传播算法
    2. 学习梯度下降
    3. 训练简单神经网络
    """
    print("\n" + "=" * 60)
    print("第2课：反向传播与训练")
    print("=" * 60)
    
    print("\n【训练神经网络学习XOR问题】")
    
    class TrainableNeuron:
        """可训练的神经元"""
        
        def __init__(self, num_inputs):
            self.weights = [random.uniform(-1, 1) for _ in range(num_inputs)]
            self.bias = random.uniform(-1, 1)
            self.learning_rate = 0.1
        
        def sigmoid(self, x):
            return 1 / (1 + math.exp(-max(min(x, 500), -500)))  # 防止溢出
        
        def sigmoid_derivative(self, x):
            return x * (1 - x)
        
        def forward(self, inputs):
            self.inputs = inputs
            total = sum(w * x for w, x in zip(self.weights, inputs)) + self.bias
            self.output = self.sigmoid(total)
            return self.output
        
        def backward(self, error):
            """反向传播更新权重"""
            delta = error * self.sigmoid_derivative(self.output)
            
            # 更新权重
            for i in range(len(self.weights)):
                self.weights[i] += self.learning_rate * delta * self.inputs[i]
            
            # 更新偏置
            self.bias += self.learning_rate * delta
            
            return delta
    
    # XOR训练数据
    training_data = [
        ([0, 0], 0),
        ([0, 1], 1),
        ([1, 0], 1),
        ([1, 1], 0)
    ]
    
    print("XOR问题训练数据：")
    print(f"{'输入':<15} {'期望输出':<10}")
    print("-" * 25)
    for inputs, target in training_data:
        print(f"{str(inputs):<15} {target:<10}")
    
    # 创建简单网络
    hidden_neurons = [TrainableNeuron(2) for _ in range(4)]
    output_neuron = TrainableNeuron(4)
    
    print("\n开始训练...")
    epochs = 5000
    
    for epoch in range(epochs):
        total_error = 0
        
        for inputs, target in training_data:
            # 前向传播
            hidden_outputs = [n.forward(inputs) for n in hidden_neurons]
            final_output = output_neuron.forward(hidden_outputs)
            
            # 计算误差
            error = target - final_output
            total_error += abs(error)
            
            # 反向传播
            output_delta = output_neuron.backward(error)
            
            for i, neuron in enumerate(hidden_neurons):
                hidden_error = output_delta * output_neuron.weights[i]
                neuron.backward(hidden_error)
        
        if (epoch + 1) % 1000 == 0:
            avg_error = total_error / len(training_data)
            print(f"Epoch {epoch + 1}/{epochs}, 平均误差: {avg_error:.6f}")
    
    print("\n训练完成！测试结果：")
    print(f"{'输入':<15} {'期望输出':<12} {'实际输出':<12} {'正确?':<8}")
    print("-" * 47)
    
    for inputs, target in training_data:
        hidden_outputs = [n.forward(inputs) for n in hidden_neurons]
        output = output_neuron.forward(hidden_outputs)
        predicted = 1 if output > 0.5 else 0
        correct = "✓" if predicted == target else "✗"
        print(f"{str(inputs):<15} {target:<12} {output:<12.4f} {correct:<8}")


# ============================================================================
# 第3课：使用TensorFlow/Keras
# ============================================================================

def lesson3_tensorflow_keras():
    """
    课程目标：
    1. 了解TensorFlow和Keras
    2. 使用Keras构建神经网络
    3. 训练和评估模型
    
    注意：需要安装TensorFlow
    """
    print("\n" + "=" * 60)
    print("第3课：使用TensorFlow/Keras")
    print("=" * 60)
    
    print("\nTensorFlow/Keras示例代码：")
    print("""
# 安装TensorFlow
# pip install tensorflow

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
import numpy as np
import matplotlib.pyplot as plt

# ===== 示例1：手写数字识别（MNIST） =====
print("=" * 50)
print("示例1：手写数字识别（MNIST数据集）")
print("=" * 50)

# 加载数据
(x_train, y_train), (x_test, y_test) = keras.datasets.mnist.load_data()

print(f"训练集大小：{x_train.shape}")
print(f"测试集大小：{x_test.shape}")

# 数据预处理
x_train = x_train.reshape(-1, 28 * 28).astype('float32') / 255
x_test = x_test.reshape(-1, 28 * 28).astype('float32') / 255

# 构建模型
model = keras.Sequential([
    layers.Dense(128, activation='relu', input_shape=(784,)),
    layers.Dropout(0.2),
    layers.Dense(64, activation='relu'),
    layers.Dropout(0.2),
    layers.Dense(10, activation='softmax')
])

# 编译模型
model.compile(
    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

# 查看模型结构
model.summary()

# 训练模型
print("\\n开始训练...")
history = model.fit(
    x_train, y_train,
    epochs=5,
    batch_size=128,
    validation_split=0.2,
    verbose=1
)

# 评估模型
test_loss, test_acc = model.evaluate(x_test, y_test, verbose=0)
print(f"\\n测试准确率：{test_acc:.4f}")

# 预测示例
predictions = model.predict(x_test[:5])
for i in range(5):
    predicted_digit = np.argmax(predictions[i])
    actual_digit = y_test[i]
    print(f"样本{i+1}：预测={predicted_digit}, 实际={actual_digit}")

# ===== 示例2：卷积神经网络（CNN） =====
print("\\n" + "=" * 50)
print("示例2：卷积神经网络（CNN）")
print("=" * 50)

# 重新加载数据（保持2D形状）
(x_train, y_train), (x_test, y_test) = keras.datasets.mnist.load_data()
x_train = x_train.reshape(-1, 28, 28, 1).astype('float32') / 255
x_test = x_test.reshape(-1, 28, 28, 1).astype('float32') / 255

# 构建CNN模型
cnn_model = keras.Sequential([
    layers.Conv2D(32, (3, 3), activation='relu', input_shape=(28, 28, 1)),
    layers.MaxPooling2D((2, 2)),
    layers.Conv2D(64, (3, 3), activation='relu'),
    layers.MaxPooling2D((2, 2)),
    layers.Flatten(),
    layers.Dense(64, activation='relu'),
    layers.Dropout(0.5),
    layers.Dense(10, activation='softmax')
])

cnn_model.compile(
    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

print("\\nCNN模型结构：")
cnn_model.summary()

# 训练CNN
print("\\n开始训练CNN...")
cnn_history = cnn_model.fit(
    x_train, y_train,
    epochs=3,
    batch_size=128,
    validation_split=0.2,
    verbose=1
)

# 评估CNN
cnn_test_loss, cnn_test_acc = cnn_model.evaluate(x_test, y_test, verbose=0)
print(f"\\nCNN测试准确率：{cnn_test_acc:.4f}")

# ===== 示例3：保存和加载模型 =====
print("\\n" + "=" * 50)
print("示例3：保存和加载模型")
print("=" * 50)

# 保存模型
model.save('mnist_model.h5')
print("✓ 模型已保存到 mnist_model.h5")

# 加载模型
loaded_model = keras.models.load_model('mnist_model.h5')
print("✓ 模型已加载")

# 使用加载的模型进行预测
loaded_predictions = loaded_model.predict(x_test[:3])
print("\\n使用加载的模型预测：")
for i in range(3):
    print(f"  样本{i+1}：{np.argmax(loaded_predictions[i])}")
""")
    
    print("\n💡 学习提示：")
    print("1. 安装TensorFlow：pip install tensorflow")
    print("2. 理解神经网络的层次结构")
    print("3. 学习不同类型的层（Dense, Conv2D等）")
    print("4. 实践不同的数据集")


# ============================================================================
# 第4课：图像识别项目
# ============================================================================

def lesson4_image_recognition():
    """
    课程目标：
    1. 理解图像识别原理
    2. 实现简单的图像分类
    3. 应用预训练模型
    """
    print("\n" + "=" * 60)
    print("第4课：图像识别项目")
    print("=" * 60)
    
    print("\n图像识别项目示例代码：")
    print("""
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input, decode_predictions
import numpy as np
from PIL import Image

# ===== 使用预训练模型进行图像识别 =====
print("=" * 50)
print("使用MobileNetV2进行图像识别")
print("=" * 50)

# 加载预训练模型
print("加载预训练模型...")
model = MobileNetV2(weights='imagenet')
print("✓ 模型加载完成")

def predict_image(img_path):
    \"\"\"预测图像内容\"\"\"
    # 加载并预处理图像
    img = image.load_img(img_path, target_size=(224, 224))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array = preprocess_input(img_array)
    
    # 预测
    predictions = model.predict(img_array)
    
    # 解码预测结果
    decoded = decode_predictions(predictions, top=3)[0]
    
    print(f"\\n图像：{img_path}")
    print("预测结果：")
    for i, (imagenet_id, label, score) in enumerate(decoded, 1):
        print(f"  {i}. {label}: {score:.2%}")

# 示例：预测图像
# predict_image('cat.jpg')
# predict_image('dog.jpg')

# ===== 自定义图像分类器 =====
print("\\n" + "=" * 50)
print("训练自定义图像分类器")
print("=" * 50)

from tensorflow.keras.preprocessing.image import ImageDataGenerator

# 数据增强
train_datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=20,
    width_shift_range=0.2,
    height_shift_range=0.2,
    horizontal_flip=True,
    validation_split=0.2
)

# 假设数据在以下目录结构：
# data/
#   train/
#     cats/
#     dogs/

# 加载训练数据
# train_generator = train_datagen.flow_from_directory(
#     'data/train',
#     target_size=(150, 150),
#     batch_size=32,
#     class_mode='binary',
#     subset='training'
# )

# validation_generator = train_datagen.flow_from_directory(
#     'data/train',
#     target_size=(150, 150),
#     batch_size=32,
#     class_mode='binary',
#     subset='validation'
# )

# 构建模型
custom_model = keras.Sequential([
    layers.Conv2D(32, (3, 3), activation='relu', input_shape=(150, 150, 3)),
    layers.MaxPooling2D(2, 2),
    layers.Conv2D(64, (3, 3), activation='relu'),
    layers.MaxPooling2D(2, 2),
    layers.Conv2D(128, (3, 3), activation='relu'),
    layers.MaxPooling2D(2, 2),
    layers.Flatten(),
    layers.Dense(512, activation='relu'),
    layers.Dropout(0.5),
    layers.Dense(1, activation='sigmoid')
])

custom_model.compile(
    optimizer='adam',
    loss='binary_crossentropy',
    metrics=['accuracy']
)

print("\\n自定义模型结构：")
custom_model.summary()

# 训练模型
# history = custom_model.fit(
#     train_generator,
#     epochs=10,
#     validation_data=validation_generator
# )

print("\\n💡 完整项目步骤：")
print("1. 收集和整理图像数据")
print("2. 数据预处理和增强")
print("3. 构建或选择模型")
print("4. 训练模型")
print("5. 评估和优化")
print("6. 部署应用")
""")


# ============================================================================
# 第5课：自然语言处理入门
# ============================================================================

def lesson5_nlp_intro():
    """
    课程目标：
    1. 了解自然语言处理
    2. 文本分类基础
    3. 情感分析应用
    """
    print("\n" + "=" * 60)
    print("第5课：自然语言处理入门")
    print("=" * 60)
    
    print("\n【简单的文本分类】")
    
    # 简单的词袋模型
    def create_vocabulary(texts):
        """创建词汇表"""
        vocab = set()
        for text in texts:
            words = text.lower().split()
            vocab.update(words)
        return sorted(list(vocab))
    
    def text_to_vector(text, vocab):
        """将文本转换为向量"""
        words = text.lower().split()
        vector = [1 if word in words else 0 for word in vocab]
        return vector
    
    # 训练数据（简单的情感分类）
    texts = [
        "这个电影真好看",
        "非常喜欢这部电影",
        "电影很棒很精彩",
        "这个电影很差",
        "不喜欢这部电影",
        "电影很无聊"
    ]
    labels = [1, 1, 1, 0, 0, 0]  # 1=正面, 0=负面
    
    # 创建词汇表
    vocab = create_vocabulary(texts)
    print(f"词汇表：{vocab}")
    
    # 转换为向量
    print("\n文本向量化：")
    for text, label in zip(texts[:2], labels[:2]):
        vector = text_to_vector(text, vocab)
        sentiment = "正面" if label == 1 else "负面"
        print(f"'{text}' ({sentiment})")
        print(f"  向量：{vector}")
    
    print("\nNLP深度学习示例代码：")
    print("""
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences

# ===== 文本分类示例 =====
print("=" * 50)
print("文本分类 - 情感分析")
print("=" * 50)

# 训练数据
texts = [
    "这个产品真的很好用",
    "质量很差不推荐购买",
    "非常满意物超所值",
    "完全不值这个价格",
    "强烈推荐给大家",
    "浪费钱不要买"
]
labels = [1, 0, 1, 0, 1, 0]  # 1=正面, 0=负面

# 文本预处理
tokenizer = Tokenizer(num_words=1000)
tokenizer.fit_on_texts(texts)

sequences = tokenizer.texts_to_sequences(texts)
padded = pad_sequences(sequences, maxlen=10, padding='post')

print(f"词汇表大小：{len(tokenizer.word_index)}")
print(f"序列示例：{sequences[0]}")
print(f"填充后：{padded[0]}")

# 构建模型
model = keras.Sequential([
    layers.Embedding(1000, 16, input_length=10),
    layers.GlobalAveragePooling1D(),
    layers.Dense(16, activation='relu'),
    layers.Dense(1, activation='sigmoid')
])

model.compile(
    optimizer='adam',
    loss='binary_crossentropy',
    metrics=['accuracy']
)

# 训练
model.fit(padded, labels, epochs=10, verbose=1)

# 预测
test_texts = ["这个很好", "不太好"]
test_sequences = tokenizer.texts_to_sequences(test_texts)
test_padded = pad_sequences(test_sequences, maxlen=10, padding='post')
predictions = model.predict(test_padded)

for text, pred in zip(test_texts, predictions):
    sentiment = "正面" if pred > 0.5 else "负面"
    print(f"'{text}' → {sentiment} ({pred[0]:.2%})")
""")


# ============================================================================
# 第6课：毕业项目 - AI应用开发
# ============================================================================

def lesson6_capstone_project():
    """
    课程目标：
    1. 综合运用所学知识
    2. 完成完整的AI项目
    3. 展示和分享成果
    """
    print("\n" + "=" * 60)
    print("第6课：毕业项目 - AI应用开发")
    print("=" * 60)
    
    print("\n【毕业项目建议】")
    
    projects = [
        {
            "name": "智能垃圾分类系统",
            "description": "使用图像识别技术自动识别垃圾类别",
            "skills": ["图像处理", "CNN", "分类模型"],
            "difficulty": "中等"
        },
        {
            "name": "学生成绩预测系统",
            "description": "根据学习数据预测学生成绩",
            "skills": ["数据分析", "回归模型", "可视化"],
            "difficulty": "简单"
        },
        {
            "name": "智能聊天机器人",
            "description": "基于NLP的对话系统",
            "skills": ["NLP", "文本处理", "对话管理"],
            "difficulty": "困难"
        },
        {
            "name": "手写数字识别应用",
            "description": "实时识别手写数字",
            "skills": ["图像处理", "神经网络", "GUI"],
            "difficulty": "中等"
        },
        {
            "name": "音乐推荐系统",
            "description": "基于用户喜好推荐音乐",
            "skills": ["推荐算法", "数据分析", "协同过滤"],
            "difficulty": "中等"
        }
    ]
    
    print("\n项目列表：")
    for i, project in enumerate(projects, 1):
        print(f"\n{i}. {project['name']}")
        print(f"   描述：{project['description']}")
        print(f"   所需技能：{', '.join(project['skills'])}")
        print(f"   难度：{project['difficulty']}")
    
    print("\n【项目开发流程】")
    steps = [
        "1. 需求分析：明确项目目标和功能",
        "2. 数据收集：收集和整理训练数据",
        "3. 模型选择：选择合适的算法和模型",
        "4. 模型训练：训练和优化模型",
        "5. 应用开发：开发用户界面",
        "6. 测试评估：测试系统性能",
        "7. 部署上线：发布应用",
        "8. 文档编写：编写项目文档"
    ]
    
    for step in steps:
        print(f"  {step}")
    
    print("\n【示例：简单的图像分类Web应用】")
    print("""
# 使用Flask创建Web应用
from flask import Flask, request, render_template
import tensorflow as tf
from PIL import Image
import numpy as np

app = Flask(__name__)

# 加载模型
model = tf.keras.models.load_model('model.h5')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return '没有文件'
    
    file = request.files['file']
    
    # 处理图像
    img = Image.open(file)
    img = img.resize((224, 224))
    img_array = np.array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    
    # 预测
    prediction = model.predict(img_array)
    result = '猫' if prediction[0][0] > 0.5 else '狗'
    
    return f'预测结果：{result}'

if __name__ == '__main__':
    app.run(debug=True)
""")
    
    print("\n💡 项目建议：")
    print("1. 选择自己感兴趣的主题")
    print("2. 从简单开始，逐步完善")
    print("3. 注重用户体验")
    print("4. 做好项目文档")
    print("5. 准备项目展示")


# ============================================================================
# 主程序
# ============================================================================

def main():
    """运行所有九年级课程示例"""
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 15 + "九年级 Python 课程示例" + " " * 15 + "║")
    print("║" + " " * 10 + "巴彦淖尔市中小学AI通识课程" + " " * 10 + "║")
    print("╚" + "=" * 58 + "╝")
    
    # 运行所有课程
    lesson1_neural_network_basics()
    lesson2_backpropagation()
    lesson3_tensorflow_keras()
    lesson4_image_recognition()
    lesson5_nlp_intro()
    lesson6_capstone_project()
    
    print("\n" + "=" * 60)
    print("🎉 所有课程示例运行完成！")
    print("=" * 60)
    print("\n💡 学习建议：")
    print("1. 深入理解深度学习原理")
    print("2. 掌握TensorFlow/Keras框架")
    print("3. 多做实际项目练习")
    print("4. 关注AI领域最新发展")
    print("5. 完成一个完整的毕业项目")
    print("\n🎓 恭喜你完成九年AI通识课程！")
    print("继续探索AI的精彩世界！🚀")


if __name__ == "__main__":
    main()
