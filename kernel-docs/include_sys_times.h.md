# times.h

## 文件路径
`include/sys/times.h`

## 文件描述
进程时间结构

## 源代码

```c
#ifndef _TIMES_H
#define _TIMES_H

#include <sys/types.h>

struct tms {
	time_t tms_utime;
	time_t tms_stime;
	time_t tms_cutime;
	time_t tms_cstime;
};

extern time_t times(struct tms * tp);

#endif

```

---
*此文档由脚本自动生成，用于 Linux 0.11 内核源码学习*
