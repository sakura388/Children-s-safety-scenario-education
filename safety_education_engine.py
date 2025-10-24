import lazyllm
import json
import logging
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from config import (
    LLM_CONFIG, SAFETY_SCENARIOS, AGE_GROUPS, EDUCATION_SERVICES,
    OUTPUT_DIRS, LOG_CONFIG, SAFETY_LEVELS
)

# 配置日志
logging.basicConfig(
    level=getattr(logging, LOG_CONFIG["level"]),
    format=LOG_CONFIG["format"],
    handlers=[
        logging.FileHandler(LOG_CONFIG["file"], encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class SafetyEducationEngine:
    """儿童安全场景教育引擎"""
    
    def __init__(self):
        """初始化安全教育引擎"""
        self.llm = self._create_llm()
        logger.info("安全教育引擎初始化完成")
    
    def _create_llm(self):
        """创建LLM实例"""
        try:
            llm = lazyllm.OnlineChatModule(
                source=LLM_CONFIG["source"],
                model=LLM_CONFIG["model"]
            )
            logger.info(f"LLM实例创建成功: {LLM_CONFIG['model']}")
            return llm
        except Exception as e:
            logger.error(f"创建LLM实例失败: {str(e)}")
            raise
    
    def generate_scenario_education(self, scenario: str, age_group: str, 
                                  scenario_type: str = "home") -> str:
        """生成场景化安全教育内容"""
        try:
            logger.info(f"开始生成场景教育内容: {scenario}, 年龄组: {age_group}")
            
            # 获取年龄组特征
            age_info = AGE_GROUPS.get(age_group, AGE_GROUPS["primary"])
            scenario_info = SAFETY_SCENARIOS.get(scenario_type, SAFETY_SCENARIOS["home"])
            
            # 构建提示词
            prompt = f'''你是一位专业的儿童安全教育专家，请为{age_info["name"]}的儿童创建关于"{scenario}"的安全教育内容。

年龄组特征：{", ".join(age_info["characteristics"])}
场景类型：{scenario_info["name"]} - {scenario_info["description"]}

请按照以下格式输出：

## 🎯 学习目标
[明确的学习目标，适合该年龄段]

## 📖 场景描述
[生动的场景描述，让孩子容易理解]

## ⚠️ 安全风险
[该场景中可能遇到的安全风险]

## 🛡️ 安全措施
[具体的安全防护措施和正确做法]

## 🚨 应急处理
[遇到危险时的应急处理方法]

## 💡 安全贴士
[日常安全小贴士，朗朗上口]

## 🎮 互动练习
[适合该年龄段的互动练习或游戏]

要求：
1. 语言简单易懂，适合{age_info["name"]}理解
2. 内容生动有趣，避免过于严肃
3. 提供具体可操作的建议
4. 包含正面引导，不要过分强调恐惧
5. 结合实际生活场景'''

            # 设置提示词
            self.llm.prompt(lazyllm.ChatPrompter(instruction=prompt))
            
            # 生成内容
            result = self.llm({})
            
            logger.info("场景教育内容生成完成")
            return result
            
        except Exception as e:
            error_msg = f"生成场景教育内容失败: {str(e)}"
            logger.error(error_msg)
            return f"抱歉，生成教育内容时出现错误。请稍后重试。\n错误信息：{error_msg}"
    
    def generate_safety_quiz(self, scenario: str, age_group: str, 
                           difficulty: str = "medium") -> str:
        """生成安全知识测试题"""
        try:
            logger.info(f"开始生成安全测试题: {scenario}, 年龄组: {age_group}")
            
            age_info = AGE_GROUPS.get(age_group, AGE_GROUPS["primary"])
            
            prompt = f'''你是一位儿童安全教育专家，请为{age_info["name"]}的儿童创建关于"{scenario}"的安全知识测试题。

请生成5道测试题，包含以下类型：
- 2道选择题（A、B、C、D四个选项）
- 2道判断题（对或错）
- 1道情景应对题（开放性问题）

格式要求：
```json
{{
  "quiz_title": "测试标题",
  "questions": [
    {{
      "id": 1,
      "type": "choice",
      "question": "题目内容",
      "options": ["A. 选项1", "B. 选项2", "C. 选项3", "D. 选项4"],
      "correct_answer": "A",
      "explanation": "答案解释"
    }},
    {{
      "id": 2,
      "type": "judge",
      "question": "题目内容",
      "correct_answer": "对",
      "explanation": "答案解释"
    }},
    {{
      "id": 3,
      "type": "scenario",
      "question": "情景描述和问题",
      "sample_answer": "参考答案",
      "key_points": ["要点1", "要点2", "要点3"]
    }}
  ]
}}
```

要求：
1. 题目难度适合{age_info["name"]}
2. 语言简单明了
3. 贴近实际生活场景
4. 答案解释要详细易懂
5. 只输出JSON格式，不要其他文字'''

            self.llm.prompt(lazyllm.ChatPrompter(instruction=prompt))
            result = self.llm({})
            
            logger.info("安全测试题生成完成")
            return result
            
        except Exception as e:
            error_msg = f"生成安全测试题失败: {str(e)}"
            logger.error(error_msg)
            return f"抱歉，生成测试题时出现错误。请稍后重试。"
    
    def generate_safety_story(self, scenario: str, age_group: str, 
                            character_name: str = "小明") -> str:
        """生成安全教育故事"""
        try:
            logger.info(f"开始生成安全故事: {scenario}, 主角: {character_name}")
            
            age_info = AGE_GROUPS.get(age_group, AGE_GROUPS["primary"])
            
            prompt = f'''你是一位优秀的儿童故事作家和安全教育专家，请创作一个关于"{scenario}"的安全教育故事。

故事要求：
- 主角名字：{character_name}
- 目标读者：{age_info["name"]}
- 故事长度：800-1200字
- 教育主题：{scenario}安全

故事结构：
1. 开头：介绍主角和背景
2. 发展：遇到安全相关的情况
3. 冲突：面临安全挑战或危险
4. 解决：运用安全知识正确应对
5. 结尾：总结安全教训

请按照以下格式输出：

## 📚 故事标题
[吸引人的故事标题]

## 👦 主要角色
- **{character_name}**：[角色描述]
- **其他角色**：[如果有的话]

## 📖 故事内容
[完整的故事内容，分段叙述]

## 🎯 安全教训
[故事传达的安全知识要点]

## 🤔 思考问题
[3-5个引导思考的问题]

要求：
1. 语言生动有趣，适合{age_info["name"]}阅读
2. 情节合理，贴近儿童生活
3. 安全知识融入自然，不生硬
4. 正面引导，传递正能量
5. 结局积极向上'''

            self.llm.prompt(lazyllm.ChatPrompter(instruction=prompt))
            result = self.llm({})
            
            logger.info("安全故事生成完成")
            return result
            
        except Exception as e:
            error_msg = f"生成安全故事失败: {str(e)}"
            logger.error(error_msg)
            return f"抱歉，生成故事时出现错误。请稍后重试。"
    
    def generate_emergency_guide(self, emergency_type: str, age_group: str) -> str:
        """生成应急处理指南"""
        try:
            logger.info(f"开始生成应急指南: {emergency_type}")
            
            age_info = AGE_GROUPS.get(age_group, AGE_GROUPS["primary"])
            
            prompt = f'''你是一位专业的儿童安全和应急处理专家，请为{age_info["name"]}创建关于"{emergency_type}"的应急处理指南。

请按照以下格式输出：

## 🚨 紧急情况：{emergency_type}

## 🔍 识别信号
[如何识别这种紧急情况的发生]

## ⚡ 立即行动（第一时间要做的）
1. [步骤1]
2. [步骤2]
3. [步骤3]

## 📞 求助方式
- **报警电话**：[相关电话号码]
- **求助对象**：[可以求助的人]
- **求助信息**：[需要说明的关键信息]

## 🛡️ 自我保护
[保护自己安全的方法]

## ❌ 禁止行为
[绝对不能做的事情]

## 🏥 后续处理
[紧急情况处理后需要注意的事项]

## 📝 记忆口诀
[朗朗上口的记忆口诀，帮助记住关键步骤]

## 🎯 练习建议
[如何在安全环境下练习应急处理]

要求：
1. 步骤清晰明确，易于{age_info["name"]}理解和执行
2. 强调安全第一，避免冒险行为
3. 提供具体的联系方式和求助方法
4. 语言简洁有力，关键信息突出
5. 包含实用的记忆技巧'''

            self.llm.prompt(lazyllm.ChatPrompter(instruction=prompt))
            result = self.llm({})
            
            logger.info("应急指南生成完成")
            return result
            
        except Exception as e:
            error_msg = f"生成应急指南失败: {str(e)}"
            logger.error(error_msg)
            return f"抱歉，生成应急指南时出现错误。请稍后重试。"
    
    def analyze_safety_scenario(self, user_description: str, age_group: str) -> str:
        """分析用户描述的安全场景并提供建议"""
        try:
            logger.info(f"开始分析安全场景: {user_description[:50]}...")
            
            age_info = AGE_GROUPS.get(age_group, AGE_GROUPS["primary"])
            
            prompt = f'''你是一位专业的儿童安全专家，请分析以下用户描述的场景，并为{age_info["name"]}提供安全建议。

用户描述的场景：
{user_description}

请按照以下格式分析：

## 🔍 场景分析
[对描述场景的专业分析]

## ⚠️ 安全风险评估
- **风险等级**：[低风险/中风险/高风险]
- **主要风险**：[列出主要安全风险]
- **潜在后果**：[可能导致的后果]

## 🛡️ 安全建议
### 预防措施
[如何预防危险发生]

### 正确做法
[在该场景中的正确行为]

### 应对方法
[遇到危险时的应对方法]

## 👨‍👩‍👧‍👦 家长指导
[给家长的建议和注意事项]

## 📚 相关学习
[推荐学习的相关安全知识]

要求：
1. 分析客观准确，不夸大也不轻视风险
2. 建议具体可行，适合{age_info["name"]}实施
3. 语言温和友善，避免造成恐慌
4. 提供正面引导和教育价值'''

            self.llm.prompt(lazyllm.ChatPrompter(instruction=prompt))
            result = self.llm({})
            
            logger.info("安全场景分析完成")
            return result
            
        except Exception as e:
            error_msg = f"分析安全场景失败: {str(e)}"
            logger.error(error_msg)
            return f"抱歉，分析场景时出现错误。请稍后重试。"
    
    def save_content_to_file(self, content: str, content_type: str, 
                           filename: str = None) -> str:
        """保存内容到文件"""
        try:
            if filename is None:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"{content_type}_{timestamp}.md"
            
            # 根据内容类型选择输出目录
            if content_type in ["story", "stories"]:
                output_dir = OUTPUT_DIRS["stories"]
            elif content_type in ["quiz", "quizzes"]:
                output_dir = OUTPUT_DIRS["quizzes"]
            elif content_type in ["guide", "guides"]:
                output_dir = OUTPUT_DIRS["guides"]
            else:
                output_dir = OUTPUT_DIRS["reports"]
            
            file_path = output_dir / filename
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            logger.info(f"内容已保存到文件: {file_path}")
            return str(file_path)
            
        except Exception as e:
            error_msg = f"保存文件失败: {str(e)}"
            logger.error(error_msg)
            return error_msg
    
    def get_safety_scenarios(self) -> Dict:
        """获取所有安全场景配置"""
        return SAFETY_SCENARIOS
    
    def get_age_groups(self) -> Dict:
        """获取所有年龄组配置"""
        return AGE_GROUPS
    
    def get_education_services(self) -> Dict:
        """获取所有教育服务配置"""
        return EDUCATION_SERVICES

# 创建全局引擎实例
safety_engine = SafetyEducationEngine()