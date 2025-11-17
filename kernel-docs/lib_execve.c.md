# execve.c

## 文件路径
`lib/execve.c`

## 文件描述
execve 系统调用库函数

## 源代码

```c
/*
 *  linux/lib/execve.c
 *
 *  (C) 1991  Linus Torvalds
 */

#define __LIBRARY__
#include <unistd.h>

_syscall3(int,execve,const char *,file,char **,argv,char **,envp)

```

---
*此文档由脚本自动生成，用于 Linux 0.11 内核源码学习*
