# Linux 0.11 内核源码文档索引

本目录包含 Linux 0.11 内核所有源代码文件的 Markdown 文档。每个文档包含：
- 文件的原始路径
- 文件功能描述
- 完整的源代码（以代码块形式展示）

## 文档总览

共 92 个源文件的文档


### 引导程序 (Boot)

- [bootsect.s](boot_bootsect.s.md) - `boot/bootsect.s`
- [head.s](boot_head.s.md) - `boot/head.s`
- [setup.s](boot_setup.s.md) - `boot/setup.s`

### 初始化 (Init)

- [main.c](init_main.c.md) - `init/main.c`

### 内核核心 (Kernel)

- [asm.s](kernel_asm.s.md) - `kernel/asm.s`
- [exit.c](kernel_exit.c.md) - `kernel/exit.c`
- [fork.c](kernel_fork.c.md) - `kernel/fork.c`
- [mktime.c](kernel_mktime.c.md) - `kernel/mktime.c`
- [panic.c](kernel_panic.c.md) - `kernel/panic.c`
- [printk.c](kernel_printk.c.md) - `kernel/printk.c`
- [sched.c](kernel_sched.c.md) - `kernel/sched.c`
- [signal.c](kernel_signal.c.md) - `kernel/signal.c`
- [sys.c](kernel_sys.c.md) - `kernel/sys.c`
- [system_call.s](kernel_system_call.s.md) - `kernel/system_call.s`
- [traps.c](kernel_traps.c.md) - `kernel/traps.c`
- [vsprintf.c](kernel_vsprintf.c.md) - `kernel/vsprintf.c`

### 块设备驱动 (Block Device Drivers)

- [drv_blk.h](kernel_blk_drv_blk.h.md) - `kernel/blk_drv/drv_blk.h`
- [drv_floppy.c](kernel_blk_drv_floppy.c.md) - `kernel/blk_drv/drv_floppy.c`
- [drv_hd.c](kernel_blk_drv_hd.c.md) - `kernel/blk_drv/drv_hd.c`
- [drv_ll_rw_blk.c](kernel_blk_drv_ll_rw_blk.c.md) - `kernel/blk_drv/drv_ll_rw_blk.c`
- [drv_ramdisk.c](kernel_blk_drv_ramdisk.c.md) - `kernel/blk_drv/drv_ramdisk.c`

### 字符设备驱动 (Character Device Drivers)

- [drv_console.c](kernel_chr_drv_console.c.md) - `kernel/chr_drv/drv_console.c`
- [drv_keyboard.S](kernel_chr_drv_keyboard.S.md) - `kernel/chr_drv/drv_keyboard.S`
- [drv_rs_io.s](kernel_chr_drv_rs_io.s.md) - `kernel/chr_drv/drv_rs_io.s`
- [drv_serial.c](kernel_chr_drv_serial.c.md) - `kernel/chr_drv/drv_serial.c`
- [drv_tty_io.c](kernel_chr_drv_tty_io.c.md) - `kernel/chr_drv/drv_tty_io.c`
- [drv_tty_ioctl.c](kernel_chr_drv_tty_ioctl.c.md) - `kernel/chr_drv/drv_tty_ioctl.c`

### 数学协处理器 (Math Coprocessor)

- [math_emulate.c](kernel_math_math_emulate.c.md) - `kernel/math/math_emulate.c`

### 内存管理 (Memory Management)

- [memory.c](mm_memory.c.md) - `mm/memory.c`
- [page.s](mm_page.s.md) - `mm/page.s`

### 文件系统 (File System)

- [bitmap.c](fs_bitmap.c.md) - `fs/bitmap.c`
- [block_dev.c](fs_block_dev.c.md) - `fs/block_dev.c`
- [buffer.c](fs_buffer.c.md) - `fs/buffer.c`
- [char_dev.c](fs_char_dev.c.md) - `fs/char_dev.c`
- [exec.c](fs_exec.c.md) - `fs/exec.c`
- [fcntl.c](fs_fcntl.c.md) - `fs/fcntl.c`
- [file_dev.c](fs_file_dev.c.md) - `fs/file_dev.c`
- [file_table.c](fs_file_table.c.md) - `fs/file_table.c`
- [inode.c](fs_inode.c.md) - `fs/inode.c`
- [ioctl.c](fs_ioctl.c.md) - `fs/ioctl.c`
- [namei.c](fs_namei.c.md) - `fs/namei.c`
- [open.c](fs_open.c.md) - `fs/open.c`
- [pipe.c](fs_pipe.c.md) - `fs/pipe.c`
- [read_write.c](fs_read_write.c.md) - `fs/read_write.c`
- [stat.c](fs_stat.c.md) - `fs/stat.c`
- [super.c](fs_super.c.md) - `fs/super.c`
- [truncate.c](fs_truncate.c.md) - `fs/truncate.c`

### 库函数 (Library)

- [_exit.c](lib__exit.c.md) - `lib/_exit.c`
- [close.c](lib_close.c.md) - `lib/close.c`
- [ctype.c](lib_ctype.c.md) - `lib/ctype.c`
- [dup.c](lib_dup.c.md) - `lib/dup.c`
- [errno.c](lib_errno.c.md) - `lib/errno.c`
- [execve.c](lib_execve.c.md) - `lib/execve.c`
- [malloc.c](lib_malloc.c.md) - `lib/malloc.c`
- [open.c](lib_open.c.md) - `lib/open.c`
- [setsid.c](lib_setsid.c.md) - `lib/setsid.c`
- [string.c](lib_string.c.md) - `lib/string.c`
- [wait.c](lib_wait.c.md) - `lib/wait.c`
- [write.c](lib_write.c.md) - `lib/write.c`

### 头文件 (Include)

- [a.out.h](include_a.out.h.md) - `include/a.out.h`
- [const.h](include_const.h.md) - `include/const.h`
- [ctype.h](include_ctype.h.md) - `include/ctype.h`
- [errno.h](include_errno.h.md) - `include/errno.h`
- [fcntl.h](include_fcntl.h.md) - `include/fcntl.h`
- [signal.h](include_signal.h.md) - `include/signal.h`
- [stdarg.h](include_stdarg.h.md) - `include/stdarg.h`
- [stddef.h](include_stddef.h.md) - `include/stddef.h`
- [string.h](include_string.h.md) - `include/string.h`
- [termios.h](include_termios.h.md) - `include/termios.h`
- [time.h](include_time.h.md) - `include/time.h`
- [unistd.h](include_unistd.h.md) - `include/unistd.h`
- [utime.h](include_utime.h.md) - `include/utime.h`

### 内核头文件 (Linux Headers)

- [config.h](include_linux_config.h.md) - `include/linux/config.h`
- [fdreg.h](include_linux_fdreg.h.md) - `include/linux/fdreg.h`
- [fs.h](include_linux_fs.h.md) - `include/linux/fs.h`
- [hdreg.h](include_linux_hdreg.h.md) - `include/linux/hdreg.h`
- [head.h](include_linux_head.h.md) - `include/linux/head.h`
- [kernel.h](include_linux_kernel.h.md) - `include/linux/kernel.h`
- [mm.h](include_linux_mm.h.md) - `include/linux/mm.h`
- [sched.h](include_linux_sched.h.md) - `include/linux/sched.h`
- [sys.h](include_linux_sys.h.md) - `include/linux/sys.h`
- [tty.h](include_linux_tty.h.md) - `include/linux/tty.h`

### 汇编头文件 (ASM Headers)

- [io.h](include_asm_io.h.md) - `include/asm/io.h`
- [memory.h](include_asm_memory.h.md) - `include/asm/memory.h`
- [segment.h](include_asm_segment.h.md) - `include/asm/segment.h`
- [system.h](include_asm_system.h.md) - `include/asm/system.h`

### 系统头文件 (System Headers)

- [stat.h](include_sys_stat.h.md) - `include/sys/stat.h`
- [times.h](include_sys_times.h.md) - `include/sys/times.h`
- [types.h](include_sys_types.h.md) - `include/sys/types.h`
- [utsname.h](include_sys_utsname.h.md) - `include/sys/utsname.h`
- [wait.h](include_sys_wait.h.md) - `include/sys/wait.h`

### 工具 (Tools)

- [build.c](tools_build.c.md) - `tools/build.c`

## 使用说明

1. 点击上方链接即可查看对应源文件的文档
2. 每个文档都包含完整的源代码和说明
3. 文档按照内核目录结构组织，便于学习和查阅

## 目录结构说明

- **boot/**: 系统引导程序，包括 bootsect、setup 和 head
- **init/**: 内核初始化代码
- **kernel/**: 内核核心功能
  - **blk_drv/**: 块设备驱动（硬盘、软盘、RAM盘）
  - **chr_drv/**: 字符设备驱动（控制台、键盘、串口）
  - **math/**: 数学协处理器仿真
- **mm/**: 内存管理（分页、内存分配）
- **fs/**: 文件系统实现（Minix 文件系统）
- **lib/**: 用户库函数
- **include/**: 各类头文件
- **tools/**: 构建工具

---

*文档自动生成时间: 2025-11-17*
