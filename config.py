import os
from pathlib import Path

# 应用基本信息
APP_NAME = "儿童安全场景教育"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = "基于LazyLLM的智能儿童安全教育助手"

# 项目根目录
PROJECT_ROOT = Path(__file__).parent

# LLM配置
LLM_CONFIG = {
    "source": "sensenova",  # LLM提供商
    "model": "DeepSeek-V3-1",  # 模型名称
    "temperature": 0.7,  # 温度参数（控制输出随机性）
    "max_tokens": 2048,  # 最大输出token数
}

# 安全场景分类配置
SAFETY_SCENARIOS = {
    "home": {
        "name": "家庭安全",
        "description": "家庭环境中的安全知识和防护措施",
        "icon": "🏠",
        "scenarios": [
            "厨房安全", "浴室安全", "阳台安全", "电器使用安全", 
            "防止烫伤", "防止跌倒", "家具安全", "药品安全"
        ]
    },
    "traffic": {
        "name": "交通安全",
        "description": "道路交通中的安全规则和注意事项",
        "icon": "🚦",
        "scenarios": [
            "过马路安全", "乘车安全", "骑车安全", "步行安全",
            "交通信号灯", "安全带使用", "校车安全", "地铁安全"
        ]
    },
    "school": {
        "name": "校园安全",
        "description": "学校环境中的安全知识和应对方法",
        "icon": "🏫",
        "scenarios": [
            "课间活动安全", "体育课安全", "实验室安全", "楼梯安全",
            "防止校园霸凌", "紧急疏散", "食堂安全", "操场安全"
        ]
    },
    "outdoor": {
        "name": "户外安全",
        "description": "户外活动中的安全防护和应急处理",
        "icon": "🌳",
        "scenarios": [
            "公园游玩安全", "野外探险安全", "游泳安全", "爬山安全",
            "防止走失", "动物接触安全", "天气安全", "户外运动安全"
        ]
    },
    "internet": {
        "name": "网络安全",
        "description": "网络使用中的安全意识和防护措施",
        "icon": "💻",
        "scenarios": [
            "个人信息保护", "防止网络诈骗", "健康上网", "网络交友安全",
            "游戏安全", "防止网络霸凌", "密码安全", "下载安全"
        ]
    },
    "stranger": {
        "name": "陌生人安全",
        "description": "与陌生人接触时的安全防范知识",
        "icon": "👤",
        "scenarios": [
            "识别可疑人员", "拒绝陌生人", "求助方法", "安全距离",
            "不跟陌生人走", "不接受陌生人物品", "紧急联系方式", "自我保护"
        ]
    }
}

# 年龄段配置
AGE_GROUPS = {
    "preschool": {
        "name": "学龄前(3-6岁)",
        "description": "适合学龄前儿童的安全教育内容",
        "icon": "👶",
        "characteristics": ["图像化教学", "简单易懂", "游戏化学习", "重复强化"]
    },
    "primary": {
        "name": "小学生(6-12岁)",
        "description": "适合小学生的安全教育内容",
        "icon": "🧒",
        "characteristics": ["故事化教学", "互动问答", "实践演练", "规则记忆"]
    },
    "middle": {
        "name": "中学生(12-18岁)",
        "description": "适合中学生的安全教育内容",
        "icon": "👦",
        "characteristics": ["案例分析", "深度思考", "责任意识", "自主判断"]
    }
}

# 教育服务配置
EDUCATION_SERVICES = {
    "scenario_learning": {
        "name": "场景学习",
        "description": "通过具体场景学习安全知识",
        "icon": "📚"
    },
    "safety_quiz": {
        "name": "安全测试",
        "description": "通过问答测试安全知识掌握程度",
        "icon": "❓"
    },
    "emergency_guide": {
        "name": "应急指南",
        "description": "紧急情况下的应对方法和步骤",
        "icon": "🚨"
    },
    "story_education": {
        "name": "故事教育",
        "description": "通过安全故事进行教育",
        "icon": "📖"
    },
    "role_play": {
        "name": "角色扮演",
        "description": "通过角色扮演练习安全应对",
        "icon": "🎭"
    },
    "safety_tips": {
        "name": "安全贴士",
        "description": "日常安全小贴士和提醒",
        "icon": "💡"
    }
}

# 输出目录配置
OUTPUT_DIRS = {
    "reports": PROJECT_ROOT / "outputs" / "reports",
    "guides": PROJECT_ROOT / "outputs" / "guides", 
    "stories": PROJECT_ROOT / "outputs" / "stories",
    "quizzes": PROJECT_ROOT / "outputs" / "quizzes"
}

# 创建输出目录
for dir_path in OUTPUT_DIRS.values():
    dir_path.mkdir(parents=True, exist_ok=True)

# Web配置
WEB_CONFIG = {
    "port": 7862,  # 端口设置
    "share": False,  # 是否创建公共链接
    "theme": "soft",  # 界面主题
    "title": APP_NAME,
    "description": APP_DESCRIPTION
}

# 日志配置
LOG_CONFIG = {
    "level": "INFO",
    "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    "file": PROJECT_ROOT / "logs" / "safety_education.log"
}

# 创建日志目录
LOG_CONFIG["file"].parent.mkdir(parents=True, exist_ok=True)

# 安全等级配置
SAFETY_LEVELS = {
    "low": {
        "name": "低风险",
        "color": "green",
        "description": "相对安全，需要基本注意"
    },
    "medium": {
        "name": "中风险", 
        "color": "yellow",
        "description": "需要特别注意和防范"
    },
    "high": {
        "name": "高风险",
        "color": "red", 
        "description": "存在严重危险，必须避免"
    }
}