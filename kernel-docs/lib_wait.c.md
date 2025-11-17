# wait.c

## 文件路径
`lib/wait.c`

## 文件描述
wait 系统调用库函数

## 源代码

```c
/*
 *  linux/lib/wait.c
 *
 *  (C) 1991  Linus Torvalds
 */

#define __LIBRARY__
#include <unistd.h>
#include <sys/wait.h>

_syscall3(pid_t,waitpid,pid_t,pid,int *,wait_stat,int,options)

pid_t wait(int * wait_stat)
{
	return waitpid(-1,wait_stat,0);
}

```

---
*此文档由脚本自动生成，用于 Linux 0.11 内核源码学习*
