# C 语言 数据类型  

<br />

# C 语言 条件语句  

## C 语言把任何非零和非空的值假定为 true，把零或 null 假定为 false

#### 1. 单 if 语句

一个 if 语句 由一个布尔表达式后跟一个或多个语句组成。

```C
#include <stdio.h>

int main()
{
    int a=5;
    if(a>0)
    {
        printf("%d > 0\n",a);
    }
    return 0;
}
```

#### 2. if...else 语句

一个 if 语句 后可跟一个可选的 else 语句，else 语句在布尔表达式为假时执行。

```C
#include <stdio.h>

int main()
{
    int a=5;
    if(a>0)
    {
        printf("%d > 0\n",a);
    }else{
        printf("%d <= 0\n",a);
    }
    return 0;
}
```

#### 3. 嵌套 if 语句

在一个 if 或 else if 语句内使用另一个 if 或 else if 语句。

```C
#include <stdio.h>

int main()
{
    int a=5;
    if(a>0)
    {
        if(a > 3){
            printf("%d > 3\n",a);
        }else{
            printf("0 < %d < 3\n",a);
        }
    }else{
        printf("%d <= 0\n",a);
    }
    return 0;
}
```

#### 4. switch 语句

一个 switch 语句允许测试一个变量等于多个值时的情况。

```C
#include <stdio.h>

int main()
{
    int a=5;
    switch(a)
    {
        case 0: printf("%d = 0\n",a); break;
        case 1: printf("%d = 1\n",a); break;
        case 2: printf("%d = 2\n",a); break;
        case 3: printf("%d = 3\n",a); break;
        case 4: printf("%d = 4\n",a); break;
        case 5: printf("%d = 5\n",a); break;
        case 6: printf("%d = 6\n",a); break;
        case 7: printf("%d = 7\n",a); break;
        default:printf("%d more than 7 or less then 0.\n",a);
    }
    return 0;
}
```

#### 5. 嵌套 switch 语句

在一个 switch 语句内使用另一个 switch 语句。

#### 6. 三目运算

`Exp1 ? Exp2 : Exp3;`  
三目运算格式如上，exp1 条件满足执行exp2，否则执行exp3.  
因此，也可将其转化成 if-else 语句

```C
#include <stdio.h>

int main()
{
    int a=5;
    a > 0 : printf("%d > 0\n",a"):printf("%d < 0\n",a);
    return 0;
}
```

# C 语言 循环语句  

## 循环语句类型

### 1. for 循环

多次执行一个语句序列，简化管理循环变量的代码。

```C
#include <stdio.h>

int main()
{
    int i;
    int a=5;
    for(i=0;i<a;i++)
    {
        printf("%d\n",i);
    }
    return 0;
}
```

### 2. while 循环

当给定条件为真时，重复语句或语句组。它会在执行循环主体之前测试条件。

```C
#include <stdio.h>

int main()
{
    int a=5;
    while(i<a)
    {
        i++;
        printf("%d\n",i);
    }
    return 0;
}
```

### 3. do...while 循环

除了它是在循环主体结尾测试条件外，其他与 while 语句类似。

### 4. 嵌套循环

在 while、for 或 do..while 循环内使用一个或多个循环。

## 控制语句类型

### 1. break 语句

终止循环或 switch 语句，程序流将继续执行紧接着循环或 switch 的下一条语句。

```C
#include <stdio.h>

int main()
{
    int i;
    int a=5;
    for(i=0;i<a;i++)
    {
        if(i == 2) break;
        printf("%d\n",i);
    }
    return 0;
}
```

### 2. continue 语句

告诉一个循环体立刻停止本次循环迭代，重新开始下次循环迭代。

```C
#include <stdio.h>

int main()
{
    int i;
    int a=5;
    for(i=0;i<a;i++)
    {
        if(i == 2) continue;
        printf("%d\n",i);
    }
    return 0;
}
```

### 3. goto 语句

将控制转移到被标记的语句。但是不建议在程序中使用 goto 语句。

# C 语言 文件读写

## 打开文件

可以使用 fopen( ) 函数来创建一个新的文件或者打开一个已有的文件，  
这个调用会初始化类型 FILE 的一个对象，类型 FILE 包含了所有用来控制流的必要的信息。  
下面是这个函数调用的原型：
`FILE *fopen( const char * filename, const char * mode );`  
其中，filename 是字符串，用来命名文件，访问模式 mode 的值可以是下列值中的一个：

| 模式  | 描述                                                                            |
|-----|-------------------------------------------------------------------------------|
| r   | 打开一个已有的文本文件，允许读取文件。                                                           |
| w   | 打开一个文本文件，允许写入文件。如果文件不存在，则会创建一个新文件。在这里，您的程序会从文件的开头写入内容。如果文件存在，则该会被截断为零长度，重新写入。 |
| a   | 打开一个文本文件，以追加模式写入文件。如果文件不存在，则会创建一个新文件。在这里，您的程序会在已有的文件内容中追加内容。                  |
| r+  | 打开一个文本文件，允许读写文件。                                                              |
| w+  | 打开一个文本文件，允许读写文件。如果文件已存在，则文件会被截断为零长度，如果文件不存在，则会创建一个新文件。                        |
| a+  | 打开一个文本文件，允许读写文件。如果文件不存在，则会创建一个新文件。读取会从文件的开头开始，写入则只能是追加模式。                     |

> 如果处理的是二进制文件，则需使用下面的访问模式代替上面的访问模式：
"rb", "wb", "ab", "rb+", "r+b", "wb+", "w+b", "ab+", "a+b"
