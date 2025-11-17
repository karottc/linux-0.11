# _exit.c

## 文件路径
`lib/_exit.c`

## 文件描述
_exit 系统调用库函数

## 源代码

```c
/*
 *  linux/lib/_exit.c
 *
 *  (C) 1991  Linus Torvalds
 */

#define __LIBRARY__
#include <unistd.h>

volatile void _exit(int exit_code)
{
	__asm__("int $0x80"::"a" (__NR_exit),"b" (exit_code));
}

```

---
*此文档由脚本自动生成，用于 Linux 0.11 内核源码学习*
