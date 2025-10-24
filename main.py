#!/usr/bin/env python3
"""
儿童安全场景教育应用 - 主启动文件

这个文件提供了应用的主要入口点，可以启动Web界面或CLI模式。
"""

import sys
import argparse
import logging
from pathlib import Path

# 添加当前目录到Python路径
sys.path.insert(0, str(Path(__file__).parent))

from config import APP_NAME, APP_VERSION, APP_DESCRIPTION, LOG_CONFIG
from safety_education_engine import safety_engine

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

def print_banner():
    """打印应用横幅"""
    banner = f"""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║  🛡️  {APP_NAME:<50}  ║
║                                                              ║
║  📝 {APP_DESCRIPTION:<50}  ║
║                                                              ║
║  🔖 版本: {APP_VERSION:<47}  ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)

def start_web_interface(port=7862, share=False):
    """启动Web界面"""
    try:
        print("🌐 正在启动Web界面...")
        print(f"   端口: {port}")
        print(f"   公共链接: {'是' if share else '否'}")
        print()
        
        from safety_education_web import SafetyEducationWebApp
        web_app = SafetyEducationWebApp()
        web_app.launch(server_port=port, share=share)
        
    except ImportError as e:
        print(f"❌ 导入Web模块失败: {str(e)}")
        print("请确保已安装gradio: pip install gradio")
        return 1
    except Exception as e:
        print(f"❌ 启动Web界面失败: {str(e)}")
        return 1
    
    return 0

def start_cli_interface():
    """启动CLI界面"""
    try:
        print("💻 启动命令行界面...")
        print("使用 --help 查看可用命令")
        print()
        
        from safety_education_cli import SafetyEducationCLI
        cli = SafetyEducationCLI()
        return cli.run()
        
    except Exception as e:
        print(f"❌ 启动CLI界面失败: {str(e)}")
        return 1

def run_quick_demo():
    """运行快速演示"""
    print("🎯 运行快速演示...")
    print()
    
    try:
        # 演示场景教育功能
        print("📚 演示：生成场景教育内容")
        print("-" * 30)
        result = safety_engine.generate_scenario_education(
            "厨房安全使用燃气灶", "primary", "home"
        )
        print(result[:500] + "..." if len(result) > 500 else result)
        print()
        
        print("✅ 演示完成！")
        print("💡 使用 'python main.py web' 启动完整的Web界面")
        print("💡 使用 'python main.py cli --help' 查看CLI命令")
        
    except Exception as e:
        print(f"❌ 演示失败: {str(e)}")
        return 1
    
    return 0

def check_dependencies():
    """检查依赖项"""
    print("🔍 检查依赖项...")
    
    required_packages = {
        'lazyllm': 'LazyLLM框架',
        'gradio': 'Web界面框架（可选）',
    }
    
    missing_packages = []
    
    for package, description in required_packages.items():
        try:
            __import__(package)
            print(f"✅ {package}: {description}")
        except ImportError:
            print(f"❌ {package}: {description} - 未安装")
            missing_packages.append(package)
    
    if missing_packages:
        print()
        print("⚠️  缺少以下依赖项:")
        for package in missing_packages:
            print(f"   pip install {package}")
        return False
    
    print("✅ 所有依赖项检查完成")
    return True

def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description=f"{APP_NAME} v{APP_VERSION}",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  python main.py                    # 显示帮助信息
  python main.py web                # 启动Web界面
  python main.py web --port 8080    # 在指定端口启动Web界面
  python main.py cli                # 启动CLI界面
  python main.py demo               # 运行快速演示
  python main.py check              # 检查依赖项
        """
    )
    
    parser.add_argument(
        'mode',
        nargs='?',
        choices=['web', 'cli', 'demo', 'check'],
        help='运行模式'
    )
    
    parser.add_argument(
        '--port',
        type=int,
        default=7862,
        help='Web界面端口号 (默认: 7862)'
    )
    
    parser.add_argument(
        '--share',
        action='store_true',
        help='创建公共链接 (仅Web模式)'
    )
    
    parser.add_argument(
        '--version',
        action='version',
        version=f'{APP_NAME} v{APP_VERSION}'
    )
    
    args = parser.parse_args()
    
    # 显示横幅
    print_banner()
    
    # 根据模式执行相应操作
    if args.mode == 'web':
        return start_web_interface(args.port, args.share)
    elif args.mode == 'cli':
        return start_cli_interface()
    elif args.mode == 'demo':
        return run_quick_demo()
    elif args.mode == 'check':
        success = check_dependencies()
        return 0 if success else 1
    else:
        # 默认显示帮助信息
        print("🚀 欢迎使用儿童安全场景教育应用！")
        print()
        print("📋 可用模式:")
        print("   web   - 启动Web界面 (推荐)")
        print("   cli   - 启动命令行界面")
        print("   demo  - 运行快速演示")
        print("   check - 检查依赖项")
        print()
        print("💡 使用示例:")
        print("   python main.py web")
        print("   python main.py cli")
        print("   python main.py demo")
        print()
        print("❓ 获取更多帮助:")
        print("   python main.py --help")
        print("   python main.py cli --help")
        
        return 0

if __name__ == "__main__":
    try:
        exit_code = main()
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n👋 用户中断，程序退出")
        sys.exit(0)
    except Exception as e:
        logger.error(f"程序异常退出: {str(e)}")
        print(f"\n❌ 程序异常退出: {str(e)}")
        sys.exit(1)