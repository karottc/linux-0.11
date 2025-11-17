# head.h

## 文件路径
`include/linux/head.h`

## 文件描述
段描述符相关定义

## 源代码

```c
#ifndef _HEAD_H
#define _HEAD_H

typedef struct desc_struct {
	unsigned long a,b;
} desc_table[256];

extern unsigned long pg_dir[1024];
extern desc_table idt,gdt;

#define GDT_NUL 0
#define GDT_CODE 1
#define GDT_DATA 2
#define GDT_TMP 3

#define LDT_NUL 0
#define LDT_CODE 1
#define LDT_DATA 2

#endif

```

---
*此文档由脚本自动生成，用于 Linux 0.11 内核源码学习*
