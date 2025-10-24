#!/usr/bin/env python3
"""
儿童安全场景教育 - 命令行界面
"""

import argparse
import sys
import json
import logging
from datetime import datetime
from pathlib import Path

from safety_education_engine import safety_engine
from config import (
    APP_NAME, APP_VERSION, SAFETY_SCENARIOS, AGE_GROUPS, 
    EDUCATION_SERVICES, OUTPUT_DIRS
)

# 配置日志
logger = logging.getLogger(__name__)

class SafetyEducationCLI:
    """儿童安全教育命令行界面"""
    
    def __init__(self):
        self.engine = safety_engine
        self.parser = self._create_parser()
    
    def _create_parser(self):
        """创建命令行参数解析器"""
        parser = argparse.ArgumentParser(
            description=f"{APP_NAME} v{APP_VERSION}",
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
示例用法：
  # 生成场景教育内容
  python safety_education_cli.py education --scenario "厨房安全" --age-group primary --type home
  
  # 生成安全测试题
  python safety_education_cli.py quiz --scenario "过马路" --age-group primary --difficulty medium
  
  # 生成安全故事
  python safety_education_cli.py story --scenario "不跟陌生人走" --age-group preschool --character "小红"
  
  # 生成应急指南
  python safety_education_cli.py emergency --type "火灾" --age-group primary
  
  # 分析安全场景
  python safety_education_cli.py analyze --description "孩子独自在家时有人敲门" --age-group primary
  
  # 列出所有可用的场景类型
  python safety_education_cli.py list --type scenarios
  
  # 列出所有年龄组
  python safety_education_cli.py list --type age-groups
            """
        )
        
        # 添加子命令
        subparsers = parser.add_subparsers(dest='command', help='可用命令')
        
        # 场景教育命令
        education_parser = subparsers.add_parser('education', help='生成场景教育内容')
        education_parser.add_argument('--scenario', required=True, help='场景描述')
        education_parser.add_argument('--age-group', choices=list(AGE_GROUPS.keys()), 
                                    default='primary', help='年龄组')
        education_parser.add_argument('--type', choices=list(SAFETY_SCENARIOS.keys()),
                                    default='home', help='场景类型')
        education_parser.add_argument('--output', help='输出文件路径')
        
        # 安全测试命令
        quiz_parser = subparsers.add_parser('quiz', help='生成安全测试题')
        quiz_parser.add_argument('--scenario', required=True, help='测试场景')
        quiz_parser.add_argument('--age-group', choices=list(AGE_GROUPS.keys()),
                               default='primary', help='年龄组')
        quiz_parser.add_argument('--difficulty', choices=['easy', 'medium', 'hard'],
                               default='medium', help='难度等级')
        quiz_parser.add_argument('--output', help='输出文件路径')
        
        # 安全故事命令
        story_parser = subparsers.add_parser('story', help='生成安全故事')
        story_parser.add_argument('--scenario', required=True, help='故事主题')
        story_parser.add_argument('--age-group', choices=list(AGE_GROUPS.keys()),
                                default='primary', help='年龄组')
        story_parser.add_argument('--character', default='小明', help='主角姓名')
        story_parser.add_argument('--output', help='输出文件路径')
        
        # 应急指南命令
        emergency_parser = subparsers.add_parser('emergency', help='生成应急指南')
        emergency_parser.add_argument('--type', required=True, help='紧急情况类型')
        emergency_parser.add_argument('--age-group', choices=list(AGE_GROUPS.keys()),
                                    default='primary', help='年龄组')
        emergency_parser.add_argument('--output', help='输出文件路径')
        
        # 场景分析命令
        analyze_parser = subparsers.add_parser('analyze', help='分析安全场景')
        analyze_parser.add_argument('--description', required=True, help='场景描述')
        analyze_parser.add_argument('--age-group', choices=list(AGE_GROUPS.keys()),
                                  default='primary', help='年龄组')
        analyze_parser.add_argument('--output', help='输出文件路径')
        
        # 列表命令
        list_parser = subparsers.add_parser('list', help='列出可用选项')
        list_parser.add_argument('--type', choices=['scenarios', 'age-groups', 'services'],
                               required=True, help='列表类型')
        
        # 启动Web界面命令
        web_parser = subparsers.add_parser('web', help='启动Web界面')
        web_parser.add_argument('--port', type=int, default=7862, help='端口号')
        web_parser.add_argument('--share', action='store_true', help='创建公共链接')
        
        return parser
    
    def run_education(self, args):
        """运行场景教育命令"""
        print(f"🎯 正在生成场景教育内容...")
        print(f"   场景：{args.scenario}")
        print(f"   年龄组：{AGE_GROUPS[args.age_group]['name']}")
        print(f"   类型：{SAFETY_SCENARIOS[args.type]['name']}")
        print()
        
        try:
            result = self.engine.generate_scenario_education(
                args.scenario, args.age_group, args.type
            )
            
            if args.output:
                self._save_to_file(result, args.output)
                print(f"✅ 内容已保存到：{args.output}")
            else:
                print("📚 生成的教育内容：")
                print("=" * 50)
                print(result)
                
        except Exception as e:
            print(f"❌ 生成失败：{str(e)}")
            return 1
        
        return 0
    
    def run_quiz(self, args):
        """运行安全测试命令"""
        print(f"❓ 正在生成安全测试题...")
        print(f"   场景：{args.scenario}")
        print(f"   年龄组：{AGE_GROUPS[args.age_group]['name']}")
        print(f"   难度：{args.difficulty}")
        print()
        
        try:
            result = self.engine.generate_safety_quiz(
                args.scenario, args.age_group, args.difficulty
            )
            
            if args.output:
                self._save_to_file(result, args.output)
                print(f"✅ 测试题已保存到：{args.output}")
            else:
                print("📋 生成的测试题：")
                print("=" * 50)
                print(result)
                
        except Exception as e:
            print(f"❌ 生成失败：{str(e)}")
            return 1
        
        return 0
    
    def run_story(self, args):
        """运行安全故事命令"""
        print(f"📖 正在生成安全故事...")
        print(f"   主题：{args.scenario}")
        print(f"   年龄组：{AGE_GROUPS[args.age_group]['name']}")
        print(f"   主角：{args.character}")
        print()
        
        try:
            result = self.engine.generate_safety_story(
                args.scenario, args.age_group, args.character
            )
            
            if args.output:
                self._save_to_file(result, args.output)
                print(f"✅ 故事已保存到：{args.output}")
            else:
                print("📚 生成的安全故事：")
                print("=" * 50)
                print(result)
                
        except Exception as e:
            print(f"❌ 生成失败：{str(e)}")
            return 1
        
        return 0
    
    def run_emergency(self, args):
        """运行应急指南命令"""
        print(f"🚨 正在生成应急指南...")
        print(f"   类型：{args.type}")
        print(f"   年龄组：{AGE_GROUPS[args.age_group]['name']}")
        print()
        
        try:
            result = self.engine.generate_emergency_guide(
                args.type, args.age_group
            )
            
            if args.output:
                self._save_to_file(result, args.output)
                print(f"✅ 应急指南已保存到：{args.output}")
            else:
                print("🆘 生成的应急指南：")
                print("=" * 50)
                print(result)
                
        except Exception as e:
            print(f"❌ 生成失败：{str(e)}")
            return 1
        
        return 0
    
    def run_analyze(self, args):
        """运行场景分析命令"""
        print(f"🔍 正在分析安全场景...")
        print(f"   描述：{args.description}")
        print(f"   年龄组：{AGE_GROUPS[args.age_group]['name']}")
        print()
        
        try:
            result = self.engine.analyze_safety_scenario(
                args.description, args.age_group
            )
            
            if args.output:
                self._save_to_file(result, args.output)
                print(f"✅ 分析结果已保存到：{args.output}")
            else:
                print("📊 安全场景分析：")
                print("=" * 50)
                print(result)
                
        except Exception as e:
            print(f"❌ 分析失败：{str(e)}")
            return 1
        
        return 0
    
    def run_list(self, args):
        """运行列表命令"""
        if args.type == 'scenarios':
            print("🏷️ 可用的安全场景类型：")
            print("=" * 30)
            for key, value in SAFETY_SCENARIOS.items():
                print(f"{value['icon']} {key}: {value['name']}")
                print(f"   描述：{value['description']}")
                print(f"   示例：{', '.join(value['scenarios'][:3])}...")
                print()
                
        elif args.type == 'age-groups':
            print("👶 可用的年龄组：")
            print("=" * 20)
            for key, value in AGE_GROUPS.items():
                print(f"{value['icon']} {key}: {value['name']}")
                print(f"   描述：{value['description']}")
                print(f"   特征：{', '.join(value['characteristics'])}")
                print()
                
        elif args.type == 'services':
            print("🛠️ 可用的教育服务：")
            print("=" * 25)
            for key, value in EDUCATION_SERVICES.items():
                print(f"{value['icon']} {key}: {value['name']}")
                print(f"   描述：{value['description']}")
                print()
        
        return 0
    
    def run_web(self, args):
        """运行Web界面命令"""
        print(f"🌐 正在启动Web界面...")
        print(f"   端口：{args.port}")
        print(f"   公共链接：{'是' if args.share else '否'}")
        print()
        
        try:
            from safety_education_web import SafetyEducationWebApp
            web_app = SafetyEducationWebApp()
            web_app.launch(server_port=args.port, share=args.share)
        except Exception as e:
            print(f"❌ 启动Web界面失败：{str(e)}")
            return 1
        
        return 0
    
    def _save_to_file(self, content, file_path):
        """保存内容到文件"""
        try:
            path = Path(file_path)
            path.parent.mkdir(parents=True, exist_ok=True)
            
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)
                
        except Exception as e:
            raise Exception(f"保存文件失败：{str(e)}")
    
    def run(self):
        """运行CLI应用"""
        args = self.parser.parse_args()
        
        if not args.command:
            self.parser.print_help()
            return 1
        
        # 显示应用信息
        print(f"🛡️ {APP_NAME} v{APP_VERSION}")
        print(f"⏰ {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("-" * 50)
        
        # 执行对应的命令
        if args.command == 'education':
            return self.run_education(args)
        elif args.command == 'quiz':
            return self.run_quiz(args)
        elif args.command == 'story':
            return self.run_story(args)
        elif args.command == 'emergency':
            return self.run_emergency(args)
        elif args.command == 'analyze':
            return self.run_analyze(args)
        elif args.command == 'list':
            return self.run_list(args)
        elif args.command == 'web':
            return self.run_web(args)
        else:
            print(f"❌ 未知命令：{args.command}")
            self.parser.print_help()
            return 1

def main():
    """主函数"""
    cli = SafetyEducationCLI()
    return cli.run()

if __name__ == "__main__":
    sys.exit(main())