/**
 * 巴彦淖尔市中小学人工智能通识课程网站
 * 核心JavaScript功能
 *
 * 功能包括：
 * - 主题切换（深色/浅色模式）
 * - 平滑滚动导航
 * - 动态内容加载
 * - 代码编辑器集成
 * - Python代码在线运行
 */

// ==================== 主题切换 ====================
class ThemeManager {
  constructor() {
    this.theme = localStorage.getItem("theme") || "light";
    this.init();
  }

  init() {
    // 应用保存的主题
    document.documentElement.setAttribute("data-theme", this.theme);

    // 绑定切换按钮
    const toggleBtn = document.getElementById("themeToggle");
    if (toggleBtn) {
      toggleBtn.addEventListener("click", () => this.toggle());
    }
  }

  toggle() {
    this.theme = this.theme === "light" ? "dark" : "light";
    document.documentElement.setAttribute("data-theme", this.theme);
    localStorage.setItem("theme", this.theme);
  }

  getTheme() {
    return this.theme;
  }
}

// ==================== 平滑滚动导航 ====================
class SmoothScroll {
  constructor() {
    this.init();
  }

  init() {
    // 为所有锚点链接添加平滑滚动
    document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
      anchor.addEventListener("click", (e) => {
        const href = anchor.getAttribute("href");
        if (href === "#") return;

        e.preventDefault();
        const target = document.querySelector(href);
        if (target) {
          target.scrollIntoView({
            behavior: "smooth",
            block: "start",
          });

          // 更新活动导航项
          this.updateActiveNav(href);
        }
      });
    });

    // 滚动时更新活动导航项
    window.addEventListener("scroll", () => this.onScroll());
  }

  updateActiveNav(href) {
    document.querySelectorAll(".navbar-menu a").forEach((link) => {
      link.classList.remove("active");
      if (link.getAttribute("href") === href) {
        link.classList.add("active");
      }
    });
  }

  onScroll() {
    const sections = document.querySelectorAll("section[id]");
    const scrollPos = window.scrollY + 100;

    sections.forEach((section) => {
      const top = section.offsetTop;
      const height = section.offsetHeight;
      const id = section.getAttribute("id");

      if (scrollPos >= top && scrollPos < top + height) {
        this.updateActiveNav(`#${id}`);
      }
    });
  }
}

// ==================== 代码编辑器管理 ====================
class CodeEditor {
  constructor(containerId) {
    this.container = document.getElementById(containerId);
    this.editor = null;
    this.output = null;
  }

  async init() {
    if (!this.container) return;

    // 创建编辑器UI
    this.createUI();

    // 加载Pyodide（Python运行环境）
    await this.loadPyodide();
  }

  createUI() {
    this.container.innerHTML = `
      <div class="code-editor-wrapper">
        <div class="code-editor-header">
          <div class="flex justify-between items-center">
            <h4>Python 代码编辑器</h4>
            <div class="flex gap-md">
              <button class="btn btn-sm btn-secondary" id="clearCode">清空</button>
              <button class="btn btn-sm btn-primary" id="runCode">▶ 运行</button>
            </div>
          </div>
        </div>
        <div class="code-editor-body">
          <textarea id="codeInput" class="code-input" placeholder="在这里输入Python代码..."># 示例代码
print("Hello, AI World!")

# 简单计算
a = 10
b = 20
print(f"{a} + {b} = {a + b}")
</textarea>
        </div>
        <div class="code-editor-output">
          <div class="code-output-header">
            <strong>输出结果：</strong>
          </div>
          <pre id="codeOutput" class="code-output">点击"运行"按钮执行代码...</pre>
        </div>
      </div>
    `;

    // 绑定事件
    document
      .getElementById("runCode")
      ?.addEventListener("click", () => this.runCode());
    document
      .getElementById("clearCode")
      ?.addEventListener("click", () => this.clearCode());
  }

  async loadPyodide() {
    try {
      // 注意：实际使用时需要引入Pyodide CDN
      // <script src="https://cdn.jsdelivr.net/pyodide/v0.24.1/full/pyodide.js"></script>
      if (typeof loadPyodide !== "undefined") {
        this.pyodide = await loadPyodide();
        this.updateOutput("✅ Python环境已就绪！", "success");
      } else {
        this.updateOutput(
          "⚠️ 离线模式：代码编辑器需要在线环境才能运行Python代码。\n请在实际部署时引入Pyodide库。",
          "warning"
        );
      }
    } catch (error) {
      this.updateOutput(`❌ 加载Python环境失败：${error.message}`, "error");
    }
  }

  async runCode() {
    const code = document.getElementById("codeInput")?.value;
    if (!code) {
      this.updateOutput("请输入代码！", "warning");
      return;
    }

    this.updateOutput("🔄 正在运行...", "info");

    try {
      if (this.pyodide) {
        // 重定向stdout
        this.pyodide.runPython(`
          import sys
          from io import StringIO
          sys.stdout = StringIO()
        `);

        // 运行用户代码
        await this.pyodide.runPythonAsync(code);

        // 获取输出
        const output = this.pyodide.runPython("sys.stdout.getvalue()");
        this.updateOutput(output || "✅ 代码执行成功（无输出）", "success");
      } else {
        // 模拟输出（离线模式）
        this.updateOutput(
          `📝 代码预览：\n${code}\n\n⚠️ 需要在线环境才能实际运行。`,
          "info"
        );
      }
    } catch (error) {
      this.updateOutput(`❌ 运行错误：\n${error.message}`, "error");
    }
  }

  clearCode() {
    const input = document.getElementById("codeInput");
    if (input) {
      input.value = "";
      this.updateOutput("代码已清空", "info");
    }
  }

  updateOutput(text, type = "info") {
    const output = document.getElementById("codeOutput");
    if (output) {
      output.textContent = text;
      output.className = `code-output code-output-${type}`;
    }
  }
}

// ==================== 课程数据管理 ====================
class CourseManager {
  constructor() {
    this.courses = this.initCourseData();
  }

  initCourseData() {
    return {
      grade1: {
        name: "一年级",
        theme: "认识AI",
        lessons: [
          { title: "AI是什么？", duration: "40分钟", type: "理论" },
          { title: "智能机器人", duration: "40分钟", type: "体验" },
          { title: "语音助手", duration: "40分钟", type: "互动" },
        ],
      },
      grade2: {
        name: "二年级",
        theme: "AI在生活中",
        lessons: [
          { title: "智能家居探索", duration: "40分钟", type: "理论" },
          { title: "人脸识别体验", duration: "40分钟", type: "实践" },
          { title: "智能推荐系统", duration: "40分钟", type: "互动" },
        ],
      },
      grade3: {
        name: "三年级",
        theme: "图形化编程",
        lessons: [
          { title: "Scratch入门", duration: "40分钟", type: "编程" },
          { title: "条件与循环", duration: "40分钟", type: "编程" },
          { title: "智能对话机器人", duration: "40分钟", type: "项目" },
        ],
      },
      grade4: {
        name: "四年级",
        theme: "Python入门",
        lessons: [
          { title: "Python环境搭建", duration: "40分钟", type: "环境" },
          { title: "变量与数据类型", duration: "40分钟", type: "编程" },
          { title: "简单计算程序", duration: "40分钟", type: "实践" },
        ],
      },
      grade5: {
        name: "五年级",
        theme: "Python进阶",
        lessons: [
          { title: "函数的定义与使用", duration: "40分钟", type: "编程" },
          { title: "模块导入", duration: "40分钟", type: "编程" },
          { title: "Turtle图形绘制", duration: "40分钟", type: "项目" },
        ],
      },
      grade6: {
        name: "六年级",
        theme: "数据处理",
        lessons: [
          { title: "列表与字典", duration: "40分钟", type: "编程" },
          { title: "文件读写", duration: "40分钟", type: "编程" },
          { title: "数据统计分析", duration: "40分钟", type: "项目" },
        ],
      },
      grade7: {
        name: "七年级",
        theme: "算法与编程",
        lessons: [
          { title: "面向对象编程", duration: "45分钟", type: "编程" },
          { title: "常用算法", duration: "45分钟", type: "算法" },
          { title: "数据可视化", duration: "45分钟", type: "项目" },
        ],
      },
      grade8: {
        name: "八年级",
        theme: "机器学习入门",
        lessons: [
          { title: "监督学习原理", duration: "45分钟", type: "理论" },
          { title: "分类与回归", duration: "45分钟", type: "实践" },
          { title: "模型评估", duration: "45分钟", type: "项目" },
        ],
      },
      grade9: {
        name: "九年级",
        theme: "深度学习与项目",
        lessons: [
          { title: "神经网络基础", duration: "45分钟", type: "理论" },
          { title: "图像识别实战", duration: "45分钟", type: "实践" },
          { title: "毕业项目", duration: "90分钟", type: "项目" },
        ],
      },
    };
  }

  getCourse(gradeId) {
    return this.courses[gradeId] || null;
  }

  getAllCourses() {
    return this.courses;
  }
}

// ==================== 工具函数 ====================
const Utils = {
  // 格式化日期
  formatDate(date) {
    return new Date(date).toLocaleDateString("zh-CN", {
      year: "numeric",
      month: "long",
      day: "numeric",
    });
  },

  // 防抖函数
  debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
      const later = () => {
        clearTimeout(timeout);
        func(...args);
      };
      clearTimeout(timeout);
      timeout = setTimeout(later, wait);
    };
  },

  // 节流函数
  throttle(func, limit) {
    let inThrottle;
    return function (...args) {
      if (!inThrottle) {
        func.apply(this, args);
        inThrottle = true;
        setTimeout(() => (inThrottle = false), limit);
      }
    };
  },

  // 复制到剪贴板
  async copyToClipboard(text) {
    try {
      await navigator.clipboard.writeText(text);
      return true;
    } catch (err) {
      console.error("复制失败:", err);
      return false;
    }
  },

  // 显示通知
  showNotification(message, type = "info") {
    const notification = document.createElement("div");
    notification.className = `notification notification-${type}`;
    notification.textContent = message;
    notification.style.cssText = `
      position: fixed;
      top: 20px;
      right: 20px;
      padding: 1rem 1.5rem;
      background: var(--bg-primary);
      border: 1px solid var(--border-color);
      border-radius: var(--border-radius-md);
      box-shadow: var(--shadow-lg);
      z-index: 9999;
      animation: slideInRight var(--transition-base) ease-out;
    `;

    document.body.appendChild(notification);

    setTimeout(() => {
      notification.style.animation = "fadeOut var(--transition-base) ease-out";
      setTimeout(() => notification.remove(), 250);
    }, 3000);
  },
};

// ==================== 初始化 ====================
document.addEventListener("DOMContentLoaded", () => {
  // 初始化主题管理器
  window.themeManager = new ThemeManager();

  // 初始化平滑滚动
  window.smoothScroll = new SmoothScroll();

  // 初始化课程管理器
  window.courseManager = new CourseManager();

  // 如果页面有代码编辑器容器，则初始化
  const editorContainer = document.getElementById("codeEditor");
  if (editorContainer) {
    window.codeEditor = new CodeEditor("codeEditor");
    window.codeEditor.init();
  }

  // 添加滚动动画
  const observerOptions = {
    threshold: 0.1,
    rootMargin: "0px 0px -50px 0px",
  };

  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.style.opacity = "1";
        entry.target.style.transform = "translateY(0)";
      }
    });
  }, observerOptions);

  // 观察所有卡片元素
  document.querySelectorAll(".card").forEach((card) => {
    card.style.opacity = "0";
    card.style.transform = "translateY(20px)";
    card.style.transition = "opacity 0.5s ease, transform 0.5s ease";
    observer.observe(card);
  });

  console.log("🤖 AI通识课程网站已加载完成！");
});

// 导出全局API
window.AIEducation = {
  ThemeManager,
  SmoothScroll,
  CodeEditor,
  CourseManager,
  Utils,
};
