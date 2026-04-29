---
name: skill-manager
description: 管理本地 Trae 技能的专业工具。支持列出 (list)、卸载 (uninstall)、删除 (delete)、修改 (modify) 和优化 (optimize) 所有本地技能。当用户需要查看已安装技能、删除不再需要的技能、或者改进现有技能的描述和指令时，使用此技能。
---

# Skill Manager (技能管理器)

本技能旨在帮助开发者高效管理 Trae 中的所有技能。它提供了对技能目录的直接访问和操作能力。

## 核心功能

1. **列出技能 (List Skills)**: 查看所有已安装的技能及其路径、状态和**功能描述**。
2. **查看详情 (Show Detail)**: 运行 `scripts/manage_skills.py show <skill-name>` 查看特定技能的元数据和目录结构。
3. **卸载/删除技能 (Uninstall/Delete)**: 安全地从本地目录中移除指定的技能。
4. **修改技能 (Modify)**: 引导用户修改技能的 `SKILL.md` 或相关脚本。
5. **优化技能 (Optimize)**: 基于 `skill-creator` 的最佳实践，分析并建议如何改进技能。

## 使用指南

### 1. 列出并了解所有技能
使用 `scripts/manage_skills.py list` 来快速预览所有技能的功能描述。

### 2. 查看特定技能详情
如果你想深入了解某个技能的内部文件结构或完整描述，运行 `scripts/manage_skills.py show <skill-name>`。

### 2. 删除技能
使用 `scripts/manage_skills.py delete <skill-name>` 来删除指定的技能。**注意：此操作不可逆。**

### 3. 优化建议
当用户想要优化某个技能时，运行 `scripts/manage_skills.py analyze <skill-name>`。它会检查：
- `SKILL.md` 是否存在。
- YAML Frontmatter 是否包含必要的 `name` 和 `description`。
- 描述是否足够详细以便触发。
- 是否遵循了渐进式披露 (Progressive Disclosure) 原则。

## 技能路径
本工具默认管理以下路径下的技能：
- `C:\Users\Administrator\.trae\skills\`

## 注意事项
- 修改技能后，建议重新运行 `package_skill.py` (如果可用) 以验证结构。
- 在执行删除操作前，请务必确认技能名称。
