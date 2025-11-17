#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
为 Linux 0.11 内核源码生成 Markdown 文档
"""

import os
import sys
from pathlib import Path

# 文件类型简介映射
FILE_DESCRIPTIONS = {
    # Boot 目录
    'boot/bootsect.s': '引导扇区程序，磁盘引导时加载的第一段代码',
    'boot/setup.s': '系统设置程序，在 bootsect 之后运行，负责硬件检测和设置',
    'boot/head.s': '内核头部程序，加载系统后运行的第一个程序',

    # Kernel 目录
    'kernel/fork.c': '进程创建相关函数，实现 fork() 系统调用',
    'kernel/exit.c': '进程退出相关函数，实现进程终止和等待',
    'kernel/sched.c': '进程调度器，实现时间片轮转调度算法',
    'kernel/signal.c': '信号处理机制实现',
    'kernel/sys.c': '系统调用实现',
    'kernel/traps.c': '陷阱和中断处理',
    'kernel/asm.s': '汇编级别的系统调用和中断处理',
    'kernel/system_call.s': '系统调用入口和分发',
    'kernel/panic.c': '内核崩溃处理函数',
    'kernel/printk.c': '内核打印函数，类似 printf',
    'kernel/vsprintf.c': '格式化字符串输出函数',
    'kernel/mktime.c': '时间转换函数',

    # Kernel 块设备驱动
    'kernel/blk_drv/hd.c': '硬盘驱动程序',
    'kernel/blk_drv/floppy.c': '软盘驱动程序',
    'kernel/blk_drv/ramdisk.c': 'RAM 盘驱动程序',
    'kernel/blk_drv/ll_rw_blk.c': '底层块设备读写函数',
    'kernel/blk_drv/blk.h': '块设备驱动头文件',

    # Kernel 字符设备驱动
    'kernel/chr_drv/console.c': '控制台（显示器）驱动程序',
    'kernel/chr_drv/serial.c': '串口驱动程序',
    'kernel/chr_drv/keyboard.S': '键盘驱动程序',
    'kernel/chr_drv/tty_io.c': 'TTY（终端）输入输出处理',
    'kernel/chr_drv/tty_ioctl.c': 'TTY ioctl 控制函数',
    'kernel/chr_drv/rs_io.s': '串口中断处理程序',

    # Kernel 数学协处理器
    'kernel/math/math_emulate.c': '数学协处理器模拟程序',

    # 文件系统
    'fs/bitmap.c': 'i节点和块位图操作',
    'fs/block_dev.c': '块设备文件操作',
    'fs/buffer.c': '缓冲区管理',
    'fs/char_dev.c': '字符设备文件操作',
    'fs/exec.c': '执行程序加载',
    'fs/fcntl.c': '文件控制相关系统调用',
    'fs/file_dev.c': '普通文件操作',
    'fs/file_table.c': '文件表管理',
    'fs/inode.c': 'i节点操作',
    'fs/ioctl.c': '设备控制系统调用',
    'fs/namei.c': '文件名到 i节点的转换',
    'fs/open.c': '文件打开/关闭操作',
    'fs/pipe.c': '管道实现',
    'fs/read_write.c': '文件读写操作',
    'fs/stat.c': '文件状态相关系统调用',
    'fs/super.c': '超级块操作',
    'fs/truncate.c': '文件截断操作',

    # 内存管理
    'mm/memory.c': '内存管理核心代码，包括分页机制',
    'mm/page.s': '页异常中断处理',

    # 初始化
    'init/main.c': '内核初始化主程序',

    # 库函数
    'lib/open.c': 'open 系统调用库函数',
    'lib/close.c': 'close 系统调用库函数',
    'lib/read.c': 'read 系统调用库函数',
    'lib/write.c': 'write 系统调用库函数',
    'lib/execve.c': 'execve 系统调用库函数',
    'lib/_exit.c': '_exit 系统调用库函数',
    'lib/wait.c': 'wait 系统调用库函数',
    'lib/dup.c': 'dup 系统调用库函数',
    'lib/setsid.c': 'setsid 系统调用库函数',
    'lib/string.c': '字符串处理函数',
    'lib/malloc.c': '内存分配函数',
    'lib/errno.c': '错误号定义',
    'lib/ctype.c': '字符类型判断函数',

    # 工具
    'tools/build.c': '内核镜像构建工具',

    # 头文件
    'include/linux/sched.h': '调度器和任务结构定义',
    'include/linux/fs.h': '文件系统数据结构定义',
    'include/linux/kernel.h': '内核常用函数和宏定义',
    'include/linux/mm.h': '内存管理相关定义',
    'include/linux/tty.h': 'TTY 数据结构定义',
    'include/linux/head.h': '段描述符相关定义',
    'include/linux/config.h': '内核配置参数',
    'include/linux/fdreg.h': '软驱控制器寄存器定义',
    'include/linux/hdreg.h': '硬盘控制器寄存器定义',
    'include/linux/sys.h': '系统调用函数指针表',
    'include/asm/io.h': '端口 I/O 内联汇编',
    'include/asm/system.h': '系统级操作内联汇编',
    'include/asm/segment.h': '段操作内联汇编',
    'include/asm/memory.h': '内存拷贝内联汇编',
    'include/errno.h': '错误号定义',
    'include/fcntl.h': '文件控制选项',
    'include/signal.h': '信号定义',
    'include/termios.h': '终端 I/O 控制',
    'include/unistd.h': 'POSIX 标准定义',
    'include/string.h': '字符串函数声明',
    'include/time.h': '时间类型定义',
    'include/ctype.h': '字符类型宏定义',
    'include/stddef.h': '标准定义',
    'include/stdarg.h': '可变参数宏',
    'include/const.h': '常量定义',
    'include/a.out.h': 'a.out 目标文件格式',
    'include/utime.h': '文件时间戳定义',
    'include/sys/types.h': '基本系统数据类型',
    'include/sys/stat.h': '文件状态结构',
    'include/sys/times.h': '进程时间结构',
    'include/sys/utsname.h': '系统名称结构',
    'include/sys/wait.h': '进程等待相关定义',
}

def get_file_description(rel_path):
    """获取文件描述"""
    if rel_path in FILE_DESCRIPTIONS:
        return FILE_DESCRIPTIONS[rel_path]

    # 通用描述
    if rel_path.endswith('.h'):
        return '头文件'
    elif rel_path.endswith('.c'):
        return 'C 源文件'
    elif rel_path.endswith(('.s', '.S', '.asm')):
        return '汇编源文件'
    else:
        return '源代码文件'

def get_language(filepath):
    """根据文件扩展名获取语言类型"""
    ext = filepath.suffix.lower()
    if ext == '.c':
        return 'c'
    elif ext == '.h':
        return 'c'
    elif ext in ['.s', '.asm']:
        return 'asm'
    elif ext == '.S':  # 大写 S 表示需要预处理的汇编
        return 'asm'
    else:
        return ''

def sanitize_filename(name):
    """清理文件名，使其适合作为 Markdown 文件名"""
    # 将路径分隔符替换为下划线
    name = name.replace('/', '_')
    name = name.replace('\\', '_')
    # 移除或替换其他特殊字符
    for char in ['<', '>', ':', '"', '|', '?', '*']:
        name = name.replace(char, '_')
    return name

def generate_markdown_doc(source_file, base_dir, output_dir):
    """为单个源文件生成 Markdown 文档"""
    source_path = Path(source_file)
    base_path = Path(base_dir)
    output_path = Path(output_dir)

    # 获取相对路径
    try:
        rel_path = source_path.relative_to(base_path)
    except ValueError:
        print(f"警告: {source_file} 不在基础目录 {base_dir} 中")
        return None

    rel_path_str = str(rel_path)

    # 生成 Markdown 文件名
    md_filename = sanitize_filename(rel_path_str) + '.md'
    md_filepath = output_path / md_filename

    # 读取源文件内容
    try:
        with open(source_file, 'r', encoding='utf-8', errors='ignore') as f:
            source_content = f.read()
    except Exception as e:
        print(f"错误: 无法读取文件 {source_file}: {e}")
        return None

    # 获取文件描述
    description = get_file_description(rel_path_str)

    # 获取语言类型
    language = get_language(source_path)

    # 生成 Markdown 内容
    md_content = f"""# {source_path.name}

## 文件路径
`{rel_path_str}`

## 文件描述
{description}

## 源代码

```{language}
{source_content}
```

---
*此文档由脚本自动生成，用于 Linux 0.11 内核源码学习*
"""

    # 写入 Markdown 文件
    try:
        with open(md_filepath, 'w', encoding='utf-8') as f:
            f.write(md_content)
        print(f"✓ 已生成: {md_filename}")
        return {
            'source': rel_path_str,
            'markdown': md_filename,
            'description': description
        }
    except Exception as e:
        print(f"错误: 无法写入文件 {md_filepath}: {e}")
        return None

def main():
    # 基础目录
    base_dir = '/home/user/linux-0.11'
    output_dir = '/home/user/linux-0.11/kernel-docs'

    # 查找所有源文件
    source_files = []
    extensions = ['*.c', '*.h', '*.s', '*.S', '*.asm']

    base_path = Path(base_dir)
    for ext in extensions:
        source_files.extend(base_path.rglob(ext))

    # 排除 kernel-docs 目录本身
    source_files = [f for f in source_files if 'kernel-docs' not in str(f)]

    # 排序
    source_files.sort()

    print(f"找到 {len(source_files)} 个源文件")
    print(f"输出目录: {output_dir}\n")

    # 生成文档
    results = []
    for source_file in source_files:
        result = generate_markdown_doc(source_file, base_dir, output_dir)
        if result:
            results.append(result)

    print(f"\n成功生成 {len(results)} 个 Markdown 文档")

    # 返回结果供索引生成使用
    return results

if __name__ == '__main__':
    main()
