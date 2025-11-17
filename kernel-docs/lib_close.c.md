# close.c

## 文件路径
`lib/close.c`

## 文件描述
close 系统调用库函数

## 源代码

```c
/*
 *  linux/lib/close.c
 *
 *  (C) 1991  Linus Torvalds
 */

#define __LIBRARY__
#include <unistd.h>

_syscall1(int,close,int,fd)

```

---
*此文档由脚本自动生成，用于 Linux 0.11 内核源码学习*
