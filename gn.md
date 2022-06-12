# GN 介绍

[下载 gn 工具](https://github.com/timniederhausen/gn/releases)  
[下载 ninja 工具](https://github.com/ninja-build/ninja/releases)  
[官方文档](https://gn.googlesource.com/gn/+/master/docs/)  

GN是谷歌为构建chromium的附产物。  
GN是一个元构建系统,可以为ninja生成构建文件。

+ [构建gn](#构建gn)

+ [跨平台构建](#跨平台构建)

+ [构建一个可执行文件](#构建一个可执行文件)

+ [构建静态库](#构建静态库)

+ [声明依赖关系](#声明依赖关系)

# 构建gn

执行以下命令，会自动生成 `out/build` 目录

```shell
gn gen out/build
```

# 跨平台构建

GN有一个host和一个target的概念.主机host是运行构建的平台,目标target是代码实际运行的平台。  
添加一下参数，可以构建对应的操作系统和芯片平台
> 如果为设置 **target_os和target_cpu** 的值，将使用主机的值即 **host_os和host_cpu**

```shell
target_os = "chromeos"
target_os = "android"
target_os = "linux"

target_cpu = "arm"
target_cpu = "x86"
target_cpu = "x64"
```

```shell
# 示例命令，构建 在x64 Linux机器上运行 的程序
gn gen out/Default --args='target_os="linux" target_cpu="x64"'
```

<br />

# 构建一个可执行文件

添加一个构建文件  
在源文件目录创建一个BUILD.gn文件并添加以下内容:

```gn
executable("hello_world") {
    sources = [
        "hello_world.c",
    ]
}
```

在目标目录中应该存在一个hello_world.c的文件，包含你期望的内容。  
现在我们仅仅需要告诉编译器需要处理这个编译文件就行了。  
打开根目录(src)下的BUILD.gn文件，将新创建的编译文件添加到其中一个根group的依赖项中：

```gn
group("root") {
    deps = [
        ...
        "//url",
        "//src:hello_world",
    ]
}
```

### 构建执行

```shell
gn gen out/Default  # 生成 ninja 
ninja -C out/Default hello_world # 编译可执行文件
out/Default/hello_world # 执行 hello_world
```

# 构建静态库

# 声明依赖关系

实现一个静态库，输入输出.
该目录中有一个源文件hello.c，它具有执行此操作的功能.
打开该目录下的BUILD.gn文件并将静态库实现代码添加到现有文件的底部:

```gn
static_library("hello") {
    sources = [
        "hello.c",
    ]
}
```

对该库生成一个依赖于这个库的可执行文件:

```gn
executable("say_hello") {
    sources = [
        "say_hello.c",
    ]
    deps = [
        ":hello",
    ]
}
```

这个可执行文件包含一个源文件，并依赖于前一个静态库.  
静态库在deps使用它的标签引用. 您可以使用完整的标签，从根路径 // 开始  
但是如果是在同一个构建文件中引用目标， 则可以使用快捷方式 :hello.  

```shell
ninja -C out/Default say_hello # 编译
out/Default/say_hello # 运行
```


......  
[回到顶部](#gn-介绍)  
......  
