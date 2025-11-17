# setsid.c

## 文件路径
`lib/setsid.c`

## 文件描述
setsid 系统调用库函数

## 源代码

```c
/*
 *  linux/lib/setsid.c
 *
 *  (C) 1991  Linus Torvalds
 */

#define __LIBRARY__
#include <unistd.h>

_syscall0(pid_t,setsid)

```

---
*此文档由脚本自动生成，用于 Linux 0.11 内核源码学习*
