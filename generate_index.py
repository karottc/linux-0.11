#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
为 Linux 0.11 内核文档生成索引
"""

from pathlib import Path
from collections import defaultdict

def generate_index():
    """生成文档索引"""
    base_dir = Path('/home/user/linux-0.11')
    docs_dir = base_dir / 'kernel-docs'

    # 获取所有 md 文件
    md_files = sorted(docs_dir.glob('*.md'))

    # 按目录分组
    grouped = defaultdict(list)

    for md_file in md_files:
        name = md_file.stem  # 不含扩展名的文件名

        # 从文件名推断原始路径
        # 例如: boot_bootsect.s.md -> boot/bootsect.s
        parts = name.split('_')

        if len(parts) >= 2:
            # 判断第一个部分是否是目录
            if parts[0] in ['boot', 'fs', 'kernel', 'mm', 'init', 'lib', 'tools', 'include']:
                directory = parts[0]

                # 特殊处理多级目录
                if parts[0] == 'kernel' and len(parts) >= 3:
                    if parts[1] in ['blk', 'chr', 'math']:
                        directory = f"{parts[0]}/{parts[1]}_drv" if parts[1] in ['blk', 'chr'] else f"{parts[0]}/{parts[1]}"
                        original_name = '_'.join(parts[2:])
                    else:
                        original_name = '_'.join(parts[1:])
                elif parts[0] == 'include':
                    if len(parts) >= 3 and parts[1] in ['asm', 'linux', 'sys']:
                        directory = f"{parts[0]}/{parts[1]}"
                        original_name = '_'.join(parts[2:])
                    else:
                        original_name = '_'.join(parts[1:])
                else:
                    original_name = '_'.join(parts[1:])

                # 恢复文件扩展名
                # original_name 可能是 bootsect.s 或 memory.c 等
                original_path = f"{directory.replace('_drv', '_drv').replace('kernel/blk', 'kernel/blk_drv').replace('kernel/chr', 'kernel/chr_drv')}"

                # 从 md 文件名推断源文件名
                # 例如 boot_bootsect.s.md 对应 boot/bootsect.s
                if parts[0] == 'kernel':
                    if len(parts) >= 3 and parts[1] in ['blk', 'chr', 'math']:
                        subdir = f"{parts[1]}_drv" if parts[1] in ['blk', 'chr'] else parts[1]
                        source_file = '_'.join(parts[2:])
                        original_path = f"kernel/{subdir}/{source_file}"
                    else:
                        source_file = '_'.join(parts[1:])
                        original_path = f"kernel/{source_file}"
                elif parts[0] == 'include':
                    if len(parts) >= 3 and parts[1] in ['asm', 'linux', 'sys']:
                        source_file = '_'.join(parts[2:])
                        original_path = f"include/{parts[1]}/{source_file}"
                    else:
                        source_file = '_'.join(parts[1:])
                        original_path = f"include/{source_file}"
                else:
                    source_file = '_'.join(parts[1:])
                    original_path = f"{parts[0]}/{source_file}"

                grouped[directory].append({
                    'md_file': md_file.name,
                    'original_path': original_path,
                    'display_name': source_file
                })
            else:
                grouped['其他'].append({
                    'md_file': md_file.name,
                    'original_path': name,
                    'display_name': name
                })
        else:
            grouped['其他'].append({
                'md_file': md_file.name,
                'original_path': name,
                'display_name': name
            })

    # 生成 Markdown 索引
    index_content = """# Linux 0.11 内核源码文档索引

本目录包含 Linux 0.11 内核所有源代码文件的 Markdown 文档。每个文档包含：
- 文件的原始路径
- 文件功能描述
- 完整的源代码（以代码块形式展示）

## 文档总览

共 {} 个源文件的文档

""".format(len(md_files))

    # 目录顺序
    dir_order = [
        'boot',
        'init',
        'kernel',
        'kernel/blk_drv',
        'kernel/chr_drv',
        'kernel/math',
        'mm',
        'fs',
        'lib',
        'include',
        'include/linux',
        'include/asm',
        'include/sys',
        'tools'
    ]

    # 目录中文名称
    dir_names = {
        'boot': '引导程序 (Boot)',
        'init': '初始化 (Init)',
        'kernel': '内核核心 (Kernel)',
        'kernel/blk_drv': '块设备驱动 (Block Device Drivers)',
        'kernel/chr_drv': '字符设备驱动 (Character Device Drivers)',
        'kernel/math': '数学协处理器 (Math Coprocessor)',
        'mm': '内存管理 (Memory Management)',
        'fs': '文件系统 (File System)',
        'lib': '库函数 (Library)',
        'include': '头文件 (Include)',
        'include/linux': '内核头文件 (Linux Headers)',
        'include/asm': '汇编头文件 (ASM Headers)',
        'include/sys': '系统头文件 (System Headers)',
        'tools': '工具 (Tools)',
    }

    # 按顺序输出各目录
    for directory in dir_order:
        if directory in grouped:
            files = sorted(grouped[directory], key=lambda x: x['display_name'])
            index_content += f"\n### {dir_names.get(directory, directory)}\n\n"
            for file_info in files:
                index_content += f"- [{file_info['display_name']}]({file_info['md_file']}) - `{file_info['original_path']}`\n"

    # 添加其他未分类的文件
    if '其他' in grouped:
        index_content += f"\n### 其他 (Others)\n\n"
        for file_info in sorted(grouped['其他'], key=lambda x: x['display_name']):
            index_content += f"- [{file_info['display_name']}]({file_info['md_file']})\n"

    # 添加使用说明
    index_content += """
## 使用说明

1. 点击上方链接即可查看对应源文件的文档
2. 每个文档都包含完整的源代码和说明
3. 文档按照内核目录结构组织，便于学习和查阅

## 目录结构说明

- **boot/**: 系统引导程序，包括 bootsect、setup 和 head
- **init/**: 内核初始化代码
- **kernel/**: 内核核心功能
  - **blk_drv/**: 块设备驱动（硬盘、软盘、RAM盘）
  - **chr_drv/**: 字符设备驱动（控制台、键盘、串口）
  - **math/**: 数学协处理器仿真
- **mm/**: 内存管理（分页、内存分配）
- **fs/**: 文件系统实现（Minix 文件系统）
- **lib/**: 用户库函数
- **include/**: 各类头文件
- **tools/**: 构建工具

---

*文档自动生成时间: 2025-11-17*
"""

    # 写入索引文件
    index_file = docs_dir / 'README.md'
    with open(index_file, 'w', encoding='utf-8') as f:
        f.write(index_content)

    print(f"✓ 索引文件已生成: {index_file}")
    print(f"  包含 {len(md_files)} 个文档的索引")

if __name__ == '__main__':
    generate_index()
