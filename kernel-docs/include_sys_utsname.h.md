# utsname.h

## 文件路径
`include/sys/utsname.h`

## 文件描述
系统名称结构

## 源代码

```c
#ifndef _SYS_UTSNAME_H
#define _SYS_UTSNAME_H

#include <sys/types.h>

struct utsname {
	char sysname[9];
	char nodename[9];
	char release[9];
	char version[9];
	char machine[9];
};

extern int uname(struct utsname * utsbuf);

#endif

```

---
*此文档由脚本自动生成，用于 Linux 0.11 内核源码学习*
