import os
import sys
import shutil

# 电脑中所有可能的技能目录
SKILLS_DIRS = {
    "Trae": r"C:\Users\Administrator\.trae\skills",
    "Claude": r"C:\Users\Administrator\.claude\skills",
    "Cursor": r"C:\Users\Administrator\.cursor\skills",
    "Cursor-IDE": r"C:\Users\Administrator\.cursor\skills-cursor"
}

def get_skill_metadata(skill_path):
    skill_md_path = os.path.join(skill_path, "SKILL.md")
    if not os.path.exists(skill_md_path):
        return None
    
    try:
        with open(skill_md_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        if content.startswith('---'):
            parts = content.split('---', 2)
            if len(parts) >= 3:
                yaml_lines = parts[1].strip().splitlines()
                metadata = {}
                for line in yaml_lines:
                    if ':' in line:
                        key, val = line.split(':', 1)
                        metadata[key.strip().lower()] = val.strip()
                return metadata
    except Exception:
        pass
    return {}

# 预置的中英文映射 (针对常见技能)
SKILL_TRANSLATIONS = {
    "discover-skills": "发现技能：基于任务目标寻找合适的技能",
    "find-skills": "查找技能：搜索并安装 Agent 技能",
    "frontend-design": "前端设计：创建高质量、生产级的前端界面",
    "planning-with-files": "文件规划：实现类似 Manus 的文件驱动任务规划",
    "skill-creator": "技能创建者：指导创建和优化 AI 技能",
    "skill-manager": "技能管理器：管理、分析和优化本地所有技能",
    "docx": "Word 处理：创建、编辑和分析 .docx 文档",
    "pdf": "PDF 处理：提取、合并、拆分和编辑 PDF 文件",
    "pptx": "PPT 处理：创建、编辑和分析幻灯片",
    "xlsx": "Excel 处理：数据处理、公式和可视化电子表格",
    # Cursor 相关技能
    "create-rule": "创建规则：为 Cursor 创建持久化的 AI 指导规则",
    "create-skill": "创建技能：指导用户为 Cursor 创建有效的技能",
    "update-cursor-settings": "更新设置：修改 Cursor/VSCode 的用户和编辑器设置",
    # Claude 相关技能
    "doc-coauthoring": "文档协作：与 Claude 结构化地协作撰写各类文档",
    "internal-comms": "内部沟通：撰写状态报告、领导更新等内部文档",
    "mcp-builder": "MCP 构建：创建 MCP 服务器以增强 Claude 的交互能力",
}

def find_skill_path(name):
    """在所有目录中查找技能路径"""
    for directory in SKILLS_DIRS.values():
        if not os.path.exists(directory):
            continue
        path = os.path.join(directory, name)
        if os.path.exists(path):
            return path
    return None

def list_skills():
    print(f"\n--- 电脑中的所有技能列表 ---")
    
    for category, directory in SKILLS_DIRS.items():
        if not os.path.exists(directory):
            continue

        print(f"\n[{category}] 路径: {directory}")
        print(f"{'技能名称':<25} | {'状态':<6} | {'备注说明 (中文)'}")
        print("-" * 90)

        try:
            skills = [d for d in os.listdir(directory) if os.path.isdir(os.path.join(directory, d))]
        except Exception:
            print(f"  (无法读取目录: {directory})")
            continue
        
        if not skills:
            print("  (无已安装技能)")
            continue

        for skill in skills:
            path = os.path.join(directory, skill)
            metadata = get_skill_metadata(path)
            
            # 优先使用预置翻译，其次使用 metadata 中的描述
            chinese_desc = SKILL_TRANSLATIONS.get(skill)
            
            if metadata is None:
                status = "无效"
                if not chinese_desc:
                    chinese_desc = "缺失 SKILL.md 文件"
            else:
                status = "有效"
                if not chinese_desc:
                    desc = metadata.get('description', '无描述')
                    chinese_desc = desc
            
            # 截断描述以便美观显示
            if len(chinese_desc) > 55:
                chinese_desc = chinese_desc[:52] + "..."
                
            print(f"{skill:<25} | {status:<6} | {chinese_desc}")
        print("-" * 90)
    print("\n")

def show_skill(name):
    skill_path = find_skill_path(name)
    if not skill_path:
        print(f"错误: 技能 '{name}' 未在任何已知目录中找到。")
        return

    metadata = get_skill_metadata(skill_path)
    print(f"\n=== 技能详情: {name} ===")
    print(f"所在目录: {os.path.dirname(skill_path)}")
    if metadata:
        for k, v in metadata.items():
            print(f"{k.capitalize()}: {v}")
    else:
        print("状态: 缺失 SKILL.md 或格式错误")
    
    # 列出目录结构
    print("\n目录结构:")
    for root, dirs, files in os.walk(skill_path):
        level = root.replace(skill_path, '').count(os.sep)
        indent = '  ' * level
        print(f"{indent}{os.path.basename(root)}/")
        sub_indent = '  ' * (level + 1)
        for f in files:
            print(f"{sub_indent}{f}")
    print("=" * 30 + "\n")

def delete_skill(name):
    skill_path = find_skill_path(name)
    if not skill_path:
        print(f"错误: 技能 '{name}' 未在任何已知目录中找到。")
        return

    confirm = input(f"确定要从 {os.path.dirname(skill_path)} 永久删除技能 '{name}' 吗? (y/N): ")
    if confirm.lower() == 'y':
        try:
            shutil.rmtree(skill_path)
            print(f"成功: 技能 '{name}' 已删除。")
        except Exception as e:
            print(f"错误: 删除失败 - {e}")
    else:
        print("操作已取消。")

def analyze_skill(name):
    skill_path = find_skill_path(name)
    if not skill_path:
        print(f"错误: 技能 '{name}' 未找到。")
        return

    skill_md_path = os.path.join(skill_path, "SKILL.md")
    if not os.path.exists(skill_md_path):
        print(f"错误: 技能 '{name}' 的 SKILL.md 未找到。")
        return

    print(f"\n--- 分析技能: {name} ---")
    print(f"路径: {skill_path}")
    
    with open(skill_md_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 简单解析 YAML Frontmatter
    if content.startswith('---'):
        parts = content.split('---', 2)
        if len(parts) >= 3:
            yaml_lines = parts[1].strip().splitlines()
            metadata = {}
            for line in yaml_lines:
                if ':' in line:
                    key, val = line.split(':', 1)
                    metadata[key.strip()] = val.strip()
            
            print("✓ YAML Frontmatter 结构检测通过。")
            
            desc = metadata.get('description', '')
            if len(desc) < 50:
                print("⚠ 建议: 技能描述 (description) 过短，可能影响触发准确度。建议增加具体触发场景。")
            else:
                print("✓ 技能描述长度适中。")
            
            if 'name' not in metadata:
                print("✗ 错误: 缺失 'name' 字段。")
            else:
                print(f"✓ 技能名称: {metadata['name']}")
        else:
            print("✗ 错误: YAML Frontmatter 格式不完整。")
    else:
        print("✗ 错误: 未发现 YAML Frontmatter (--- 开始)。")

    # 检查指令内容
    if "Progressive Disclosure" not in content and "渐进式披露" not in content:
        if len(content.splitlines()) > 200:
            print("⚠ 建议: SKILL.md 内容较长，考虑使用渐进式披露原则将详细内容移至 references/ 目录。")
    
    print("-" * 30 + "\n")

def main():
    if len(sys.argv) < 2:
        print("用法: python manage_skills.py [list | show <name> | delete <name> | analyze <name>]")
        return

    command = sys.argv[1].lower()
    
    if command == "list":
        list_skills()
    elif command == "show" and len(sys.argv) > 2:
        show_skill(sys.argv[2])
    elif command == "delete" and len(sys.argv) > 2:
        delete_skill(sys.argv[2])
    elif command == "analyze" and len(sys.argv) > 2:
        analyze_skill(sys.argv[2])
    else:
        print("未知命令或缺少参数。")

if __name__ == "__main__":
    main()
