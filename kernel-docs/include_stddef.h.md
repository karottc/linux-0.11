# stddef.h

## 文件路径
`include/stddef.h`

## 文件描述
标准定义

## 源代码

```c
#ifndef _STDDEF_H
#define _STDDEF_H

#ifndef _PTRDIFF_T
#define _PTRDIFF_T
typedef long ptrdiff_t;
#endif

#ifndef _SIZE_T
#define _SIZE_T
typedef unsigned long size_t;
#endif

#undef NULL
#define NULL ((void *)0)

#define offsetof(TYPE, MEMBER) ((size_t) &((TYPE *)0)->MEMBER)

#endif

```

---
*此文档由脚本自动生成，用于 Linux 0.11 内核源码学习*
