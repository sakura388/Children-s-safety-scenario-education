# 🛡️ 儿童安全场景教育

基于LazyLLM的智能儿童安全教育助手，通过AI技术为不同年龄段的儿童提供个性化的安全教育内容。

## ✨ 功能特色

### 🎯 场景化教育
- **多场景覆盖**：家庭、交通、校园、户外、网络、陌生人等6大安全场景
- **年龄分层**：针对学龄前(3-6岁)、小学生(6-12岁)、中学生(12-18岁)提供适龄内容
- **个性化内容**：根据具体场景和年龄特点生成定制化教育材料

### 📚 丰富的教育形式
- **📖 场景学习**：通过具体场景学习安全知识和防护措施
- **❓ 安全测试**：互动问答测试安全知识掌握程度
- **📚 安全故事**：生动有趣的故事化安全教育
- **🚨 应急指南**：紧急情况下的应对方法和步骤
- **🔍 场景分析**：专业的安全场景分析和建议

### 🌐 多种使用方式
- **Web界面**：友好的图形化界面，适合家长和孩子一起使用
- **命令行工具**：便捷的CLI工具，适合批量生成教育内容
- **API接口**：可集成到其他应用中

## 🚀 快速开始

### 环境要求
- Python 3.8+
- LazyLLM框架
- Gradio (Web界面)

### 安装步骤

1. **克隆项目**
```bash
cd 儿童安全场景教育
```

2. **安装依赖**
```bash
pip install -r requirements.txt
```

3. **配置LazyLLM**
确保已正确配置LazyLLM的API密钥和模型访问权限。

### 启动应用

#### 🌐 Web界面模式（推荐）
```bash
python main.py web
```
然后在浏览器中访问 `http://localhost:7862`

#### 💻 命令行模式
```bash
# 查看帮助
python main.py cli --help

# 生成场景教育内容
python main.py cli education --scenario "厨房安全" --age-group primary --type home

# 生成安全测试题
python main.py cli quiz --scenario "过马路" --age-group primary --difficulty medium

# 生成安全故事
python main.py cli story --scenario "不跟陌生人走" --age-group preschool --character "小红"
```

#### 🎯 快速演示
```bash
python main.py demo
```

## 📋 功能详解

### 🏷️ 安全场景类型

| 场景类型 | 图标 | 描述 | 示例场景 |
|---------|------|------|----------|
| 家庭安全 | 🏠 | 家庭环境中的安全知识 | 厨房安全、浴室安全、阳台安全 |
| 交通安全 | 🚦 | 道路交通中的安全规则 | 过马路安全、乘车安全、骑车安全 |
| 校园安全 | 🏫 | 学校环境中的安全知识 | 课间活动、体育课、实验室安全 |
| 户外安全 | 🌳 | 户外活动中的安全防护 | 公园游玩、野外探险、游泳安全 |
| 网络安全 | 💻 | 网络使用中的安全意识 | 个人信息保护、防止网络诈骗 |
| 陌生人安全 | 👤 | 与陌生人接触时的防范 | 识别可疑人员、拒绝陌生人 |

### 👶 年龄组特征

| 年龄组 | 图标 | 年龄范围 | 教学特征 |
|--------|------|----------|----------|
| 学龄前 | 👶 | 3-6岁 | 图像化教学、简单易懂、游戏化学习 |
| 小学生 | 🧒 | 6-12岁 | 故事化教学、互动问答、实践演练 |
| 中学生 | 👦 | 12-18岁 | 案例分析、深度思考、责任意识 |

## 🛠️ 项目结构

```
儿童安全场景教育/
├── config.py                    # 配置文件
├── safety_education_engine.py   # 核心引擎
├── safety_education_web.py      # Web界面
├── safety_education_cli.py      # 命令行界面
├── main.py                      # 主启动文件
├── requirements.txt             # 依赖项
├── README.md                    # 项目说明
├── logs/                        # 日志目录
│   └── safety_education.log
└── outputs/                     # 输出目录
    ├── reports/                 # 分析报告
    ├── guides/                  # 教育指南
    ├── stories/                 # 安全故事
    └── quizzes/                 # 测试题目
```

## 🎮 使用示例

### Web界面使用

1. **场景教育**
   - 选择安全场景类型（如"家庭安全"）
   - 输入具体场景（如"厨房使用燃气灶"）
   - 选择年龄组（如"小学生"）
   - 点击"生成教育内容"

2. **安全测试**
   - 输入测试场景（如"过马路安全"）
   - 选择年龄组和难度等级
   - 生成针对性测试题目

3. **安全故事**
   - 输入故事主题（如"不跟陌生人走"）
   - 自定义主角姓名
   - 生成生动有趣的安全教育故事

### CLI使用示例

```bash
# 生成家庭安全教育内容
python safety_education_cli.py education \
  --scenario "厨房安全使用燃气灶" \
  --age-group primary \
  --type home \
  --output "厨房安全教育.md"

# 生成交通安全测试题
python safety_education_cli.py quiz \
  --scenario "过马路安全" \
  --age-group primary \
  --difficulty medium \
  --output "交通安全测试.json"

# 生成陌生人安全故事
python safety_education_cli.py story \
  --scenario "不跟陌生人走" \
  --age-group preschool \
  --character "小红" \
  --output "陌生人安全故事.md"

# 生成火灾应急指南
python safety_education_cli.py emergency \
  --type "火灾" \
  --age-group primary \
  --output "火灾应急指南.md"

# 分析安全场景
python safety_education_cli.py analyze \
  --description "孩子独自在家时有人敲门" \
  --age-group primary \
  --output "场景分析报告.md"
```

## ⚙️ 配置说明

### LLM配置
在 `config.py` 中可以配置LLM相关参数：

```python
LLM_CONFIG = {
    "source": "sensenova",      # LLM提供商
    "model": "DeepSeek-V3-1",   # 模型名称
    "temperature": 0.7,         # 温度参数
    "max_tokens": 2048,         # 最大输出token数
}
```

### Web界面配置
```python
WEB_CONFIG = {
    "port": 7862,               # 端口设置
    "share": False,             # 是否创建公共链接
    "theme": "soft",            # 界面主题
}
```

## 🔧 开发指南

### 添加新的安全场景
1. 在 `config.py` 的 `SAFETY_SCENARIOS` 中添加新场景
2. 更新相关的提示词模板
3. 测试新场景的内容生成

### 扩展年龄组
1. 在 `config.py` 的 `AGE_GROUPS` 中添加新年龄组
2. 调整提示词以适应新年龄组的特征
3. 更新界面选项

### 自定义教育服务
1. 在 `safety_education_engine.py` 中添加新的生成方法
2. 在Web界面和CLI中添加对应的接口
3. 更新配置文件中的服务列表

## 📝 输出格式

### 教育内容格式
- **学习目标**：明确的学习目标
- **场景描述**：生动的场景描述
- **安全风险**：潜在的安全风险
- **安全措施**：具体的防护措施
- **应急处理**：紧急情况应对
- **安全贴士**：实用的安全小贴士
- **互动练习**：适龄的互动练习

### 测试题格式
- **选择题**：多选一的安全知识测试
- **判断题**：对错判断的安全认知测试
- **情景题**：开放性的情景应对测试

## 🤝 贡献指南

欢迎贡献代码、报告问题或提出改进建议！

1. Fork 项目
2. 创建功能分支
3. 提交更改
4. 推送到分支
5. 创建 Pull Request

## 📄 许可证

本项目采用 MIT 许可证。

## 🙏 致谢

- [LazyLLM](https://github.com/LazyAGI/LazyLLM) - 强大的LLM应用框架
- [Gradio](https://gradio.app/) - 优秀的机器学习Web界面框架

## 📞 联系我们

如有问题或建议，请通过以下方式联系：

- 📧 邮箱：[your-email@example.com]
- 🐛 问题反馈：[GitHub Issues]
- 💬 讨论交流：[GitHub Discussions]

---

🛡️ **让我们一起为孩子们创造更安全的成长环境！** 🛡️