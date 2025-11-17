# write.c

## 文件路径
`lib/write.c`

## 文件描述
write 系统调用库函数

## 源代码

```c
/*
 *  linux/lib/write.c
 *
 *  (C) 1991  Linus Torvalds
 */

#define __LIBRARY__
#include <unistd.h>

_syscall3(int,write,int,fd,const char *,buf,off_t,count)

```

---
*此文档由脚本自动生成，用于 Linux 0.11 内核源码学习*
