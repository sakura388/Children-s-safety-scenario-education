import gradio as gr
import json
import logging
from datetime import datetime
from safety_education_engine import safety_engine
from config import (
    APP_NAME, APP_DESCRIPTION, WEB_CONFIG, SAFETY_SCENARIOS, 
    AGE_GROUPS, EDUCATION_SERVICES
)

# 配置日志
logger = logging.getLogger(__name__)

class SafetyEducationWebApp:
    """儿童安全教育Web应用"""
    
    def __init__(self):
        self.engine = safety_engine
        logger.info("Web应用初始化完成")
    
    def create_scenario_education_interface(self):
        """创建场景教育界面"""
        with gr.Row():
            with gr.Column(scale=1):
                scenario_type = gr.Dropdown(
                    choices=list(SAFETY_SCENARIOS.keys()),
                    label="🏷️ 安全场景类型",
                    value="home"
                )
                
                scenario_input = gr.Textbox(
                    label="📝 具体场景描述",
                    placeholder="例如：厨房使用燃气灶",
                    lines=2
                )
                
                age_group = gr.Dropdown(
                    choices=list(AGE_GROUPS.keys()),
                    label="👶 年龄组",
                    value="primary"
                )
                
                generate_btn = gr.Button("🎯 生成教育内容", variant="primary")
                
            with gr.Column(scale=2):
                education_output = gr.Markdown(
                    label="📚 教育内容",
                    value="请选择场景类型、输入具体场景并点击生成按钮"
                )
        
        def generate_education(scenario_type_val, scenario_val, age_group_val):
            if not scenario_val.strip():
                return "⚠️ 请输入具体的场景描述"
            
            try:
                result = self.engine.generate_scenario_education(
                    scenario_val, age_group_val, scenario_type_val
                )
                return result
            except Exception as e:
                return f"❌ 生成失败：{str(e)}"
        
        generate_btn.click(
            fn=generate_education,
            inputs=[scenario_type, scenario_input, age_group],
            outputs=education_output
        )
        
        return scenario_type, scenario_input, age_group, education_output
    
    def create_safety_quiz_interface(self):
        """创建安全测试界面"""
        with gr.Row():
            with gr.Column(scale=1):
                quiz_scenario = gr.Textbox(
                    label="📝 测试场景",
                    placeholder="例如：过马路安全",
                    lines=2
                )
                
                quiz_age_group = gr.Dropdown(
                    choices=list(AGE_GROUPS.keys()),
                    label="👶 年龄组",
                    value="primary"
                )
                
                quiz_difficulty = gr.Dropdown(
                    choices=["easy", "medium", "hard"],
                    label="📊 难度等级",
                    value="medium"
                )
                
                generate_quiz_btn = gr.Button("❓ 生成测试题", variant="primary")
                
            with gr.Column(scale=2):
                quiz_output = gr.Markdown(
                    label="📋 测试题目",
                    value="请输入测试场景并点击生成按钮"
                )
        
        def generate_quiz(scenario, age_group_val, difficulty):
            if not scenario.strip():
                return "⚠️ 请输入测试场景"
            
            try:
                result = self.engine.generate_safety_quiz(
                    scenario, age_group_val, difficulty
                )
                return result
            except Exception as e:
                return f"❌ 生成失败：{str(e)}"
        
        generate_quiz_btn.click(
            fn=generate_quiz,
            inputs=[quiz_scenario, quiz_age_group, quiz_difficulty],
            outputs=quiz_output
        )
        
        return quiz_scenario, quiz_age_group, quiz_difficulty, quiz_output
    
    def create_safety_story_interface(self):
        """创建安全故事界面"""
        with gr.Row():
            with gr.Column(scale=1):
                story_scenario = gr.Textbox(
                    label="📖 故事主题",
                    placeholder="例如：不跟陌生人走",
                    lines=2
                )
                
                story_age_group = gr.Dropdown(
                    choices=list(AGE_GROUPS.keys()),
                    label="👶 年龄组",
                    value="primary"
                )
                
                character_name = gr.Textbox(
                    label="👦 主角姓名",
                    value="小明",
                    placeholder="故事主角的名字"
                )
                
                generate_story_btn = gr.Button("📚 生成安全故事", variant="primary")
                
            with gr.Column(scale=2):
                story_output = gr.Markdown(
                    label="📖 安全故事",
                    value="请输入故事主题并点击生成按钮"
                )
        
        def generate_story(scenario, age_group_val, char_name):
            if not scenario.strip():
                return "⚠️ 请输入故事主题"
            
            if not char_name.strip():
                char_name = "小明"
            
            try:
                result = self.engine.generate_safety_story(
                    scenario, age_group_val, char_name
                )
                return result
            except Exception as e:
                return f"❌ 生成失败：{str(e)}"
        
        generate_story_btn.click(
            fn=generate_story,
            inputs=[story_scenario, story_age_group, character_name],
            outputs=story_output
        )
        
        return story_scenario, story_age_group, character_name, story_output
    
    def create_emergency_guide_interface(self):
        """创建应急指南界面"""
        with gr.Row():
            with gr.Column(scale=1):
                emergency_type = gr.Textbox(
                    label="🚨 紧急情况类型",
                    placeholder="例如：火灾、地震、溺水等",
                    lines=2
                )
                
                emergency_age_group = gr.Dropdown(
                    choices=list(AGE_GROUPS.keys()),
                    label="👶 年龄组",
                    value="primary"
                )
                
                generate_guide_btn = gr.Button("🆘 生成应急指南", variant="primary")
                
            with gr.Column(scale=2):
                guide_output = gr.Markdown(
                    label="🚨 应急指南",
                    value="请输入紧急情况类型并点击生成按钮"
                )
        
        def generate_guide(emergency, age_group_val):
            if not emergency.strip():
                return "⚠️ 请输入紧急情况类型"
            
            try:
                result = self.engine.generate_emergency_guide(
                    emergency, age_group_val
                )
                return result
            except Exception as e:
                return f"❌ 生成失败：{str(e)}"
        
        generate_guide_btn.click(
            fn=generate_guide,
            inputs=[emergency_type, emergency_age_group],
            outputs=guide_output
        )
        
        return emergency_type, emergency_age_group, guide_output
    
    def create_scenario_analysis_interface(self):
        """创建场景分析界面"""
        with gr.Row():
            with gr.Column(scale=1):
                user_description = gr.Textbox(
                    label="📝 场景描述",
                    placeholder="请详细描述您遇到的安全场景或担心的情况...",
                    lines=5
                )
                
                analysis_age_group = gr.Dropdown(
                    choices=list(AGE_GROUPS.keys()),
                    label="👶 年龄组",
                    value="primary"
                )
                
                analyze_btn = gr.Button("🔍 分析场景", variant="primary")
                
            with gr.Column(scale=2):
                analysis_output = gr.Markdown(
                    label="📊 安全分析",
                    value="请描述您的场景并点击分析按钮"
                )
        
        def analyze_scenario(description, age_group_val):
            if not description.strip():
                return "⚠️ 请输入场景描述"
            
            try:
                result = self.engine.analyze_safety_scenario(
                    description, age_group_val
                )
                return result
            except Exception as e:
                return f"❌ 分析失败：{str(e)}"
        
        analyze_btn.click(
            fn=analyze_scenario,
            inputs=[user_description, analysis_age_group],
            outputs=analysis_output
        )
        
        return user_description, analysis_age_group, analysis_output
    
    def create_app(self):
        """创建完整的Web应用"""
        with gr.Blocks(
            title=WEB_CONFIG["title"],
            theme=WEB_CONFIG["theme"]
        ) as app:
            
            # 应用标题和描述
            gr.Markdown(f"""
            # 🛡️ {APP_NAME}
            
            {APP_DESCRIPTION}
            
            ---
            """)
            
            # 创建标签页
            with gr.Tabs():
                
                # 场景教育标签页
                with gr.TabItem("🎯 场景教育"):
                    gr.Markdown("### 📚 通过具体场景学习安全知识")
                    self.create_scenario_education_interface()
                
                # 安全测试标签页
                with gr.TabItem("❓ 安全测试"):
                    gr.Markdown("### 📋 通过问答测试安全知识掌握程度")
                    self.create_safety_quiz_interface()
                
                # 安全故事标签页
                with gr.TabItem("📖 安全故事"):
                    gr.Markdown("### 📚 通过生动故事学习安全知识")
                    self.create_safety_story_interface()
                
                # 应急指南标签页
                with gr.TabItem("🚨 应急指南"):
                    gr.Markdown("### 🆘 学习紧急情况下的应对方法")
                    self.create_emergency_guide_interface()
                
                # 场景分析标签页
                with gr.TabItem("🔍 场景分析"):
                    gr.Markdown("### 📊 分析具体安全场景并获得专业建议")
                    self.create_scenario_analysis_interface()
                
                # 帮助信息标签页
                with gr.TabItem("ℹ️ 使用帮助"):
                    gr.Markdown(f"""
                    ## 🌟 功能介绍
                    
                    ### 🎯 场景教育
                    - 选择安全场景类型（家庭、交通、校园等）
                    - 输入具体场景描述
                    - 选择适合的年龄组
                    - 获得详细的安全教育内容
                    
                    ### ❓ 安全测试
                    - 输入要测试的安全场景
                    - 选择年龄组和难度等级
                    - 获得针对性的测试题目
                    
                    ### 📖 安全故事
                    - 输入故事主题
                    - 自定义主角姓名
                    - 获得生动有趣的安全教育故事
                    
                    ### 🚨 应急指南
                    - 输入紧急情况类型
                    - 获得详细的应急处理步骤
                    
                    ### 🔍 场景分析
                    - 描述具体的安全场景或担忧
                    - 获得专业的安全分析和建议
                    
                    ## 📋 年龄组说明
                    
                    - **👶 学龄前(3-6岁)**：图像化教学，简单易懂
                    - **🧒 小学生(6-12岁)**：故事化教学，互动问答
                    - **👦 中学生(12-18岁)**：案例分析，深度思考
                    
                    ## 🏷️ 安全场景类型
                    
                    - **🏠 家庭安全**：厨房、浴室、阳台等家庭环境安全
                    - **🚦 交通安全**：过马路、乘车、骑车等交通安全
                    - **🏫 校园安全**：课间活动、体育课、实验室等校园安全
                    - **🌳 户外安全**：公园游玩、野外探险、游泳等户外安全
                    - **💻 网络安全**：个人信息保护、防止网络诈骗等
                    - **👤 陌生人安全**：识别可疑人员、拒绝陌生人等
                    
                    ---
                    
                    💡 **提示**：请根据孩子的实际年龄和理解能力选择合适的年龄组，以获得最佳的教育效果。
                    """)
            
            # 页脚信息
            gr.Markdown(f"""
            ---
            
            <div style="text-align: center; color: #666; font-size: 12px;">
                {APP_NAME} v{WEB_CONFIG.get('version', '1.0.0')} | 
                基于 LazyLLM 构建 | 
                生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            </div>
            """)
        
        return app
    
    def launch(self, **kwargs):
        """启动Web应用"""
        app = self.create_app()
        
        launch_config = {
            "server_port": WEB_CONFIG["port"],
            "share": WEB_CONFIG["share"],
            "inbrowser": True,
            **kwargs
        }
        
        logger.info(f"启动Web应用，端口：{launch_config['server_port']}")
        app.launch(**launch_config)

def main():
    """主函数"""
    web_app = SafetyEducationWebApp()
    web_app.launch()

if __name__ == "__main__":
    main()