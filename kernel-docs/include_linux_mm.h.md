# mm.h

## 文件路径
`include/linux/mm.h`

## 文件描述
内存管理相关定义

## 源代码

```c
#ifndef _MM_H
#define _MM_H

#define PAGE_SIZE 4096

extern unsigned long get_free_page(void);
extern unsigned long put_page(unsigned long page,unsigned long address);
extern void free_page(unsigned long addr);

#endif

```

---
*此文档由脚本自动生成，用于 Linux 0.11 内核源码学习*
