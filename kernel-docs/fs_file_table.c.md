# file_table.c

## 文件路径
`fs/file_table.c`

## 文件描述
文件表管理

## 源代码

```c
/*
 *  linux/fs/file_table.c
 *
 *  (C) 1991  Linus Torvalds
 */

#include <linux/fs.h>

struct file file_table[NR_FILE];    // 文件表数组（64项）

```

---
*此文档由脚本自动生成，用于 Linux 0.11 内核源码学习*
