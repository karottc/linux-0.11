# utime.h

## 文件路径
`include/utime.h`

## 文件描述
文件时间戳定义

## 源代码

```c
#ifndef _UTIME_H
#define _UTIME_H

#include <sys/types.h>	/* I know - shouldn't do this, but .. */

struct utimbuf {
	time_t actime;
	time_t modtime;
};

extern int utime(const char *filename, struct utimbuf *times);

#endif

```

---
*此文档由脚本自动生成，用于 Linux 0.11 内核源码学习*
