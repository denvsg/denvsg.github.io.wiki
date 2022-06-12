# shell 知识  

+ [symbol shell的符号](#symbol-shell的符号))  
+ [if 条件语句](#if-条件语句)  
  + [if 条件判断](#if-条件判断)  
  + [if-语句的分支结构](#if-语句的分支结构)  
+ [while 语句](#while-语句)  
+ [shell 循环](#shell-循环)  
  + [for-循环常见类型](#for-循环常见类型)  
  + [while-循环常见类型](#while-循环常见类型)  
  + [util-循环常见类型](#util-循环常见类型)  
+ [grep 命令使用](#git-配置)  
+ [sed 命令使用](#sed-命令使用)  
+ [awk 命令使用](#awk-命令使用)  

# symbol shell的符号  

+ 执行脚本，在当前shell执行不需要执行权限，同 source  
+ $ 标记变量和参数
+ ^ 正则表达式的起始和排除
+ ()  子 shell 执行
+ $()  替换命令，同反引号 `\`\``
+ (())  比较数值，类似C语言，如类C for循环
+ [] 条件测试，同test 命令
+ $[] 整数数学计算
+ [[]] 条件测试，支持拓展符号和正则表达式
+ {}  表示连续字符， 如{1..9}={1 2 3 4 5 6 7 8 9}
+ ${} 变量标记和字符串的提取和替换  
+ ～
+ ？
+ &
+ \*
+ \+

# if 条件语句

shell 的判断语句有三种：
1： test 条件表达式  
2： [ 条件表达式 ]  
3： `[[ 条件表达式 ]]`
其中，test+表达式 与 [] 一样，所以[] 中的字段需要使用空格隔开
`[[]]` 和 [] 的区别为 双[] 支持拓展语法
> 注意：==，!= 符号默认是字符测试

## if 条件判断

以等于为例：

| 符号  | 意义   |
|-----|------|
| -eq | 等于   |
| -ne | 不等于  |
| -gt | 大于   |
| -lt | 小于   |
| -ge | 大于等于 |
| -le | 小于等于 |

### 1.1 等于判断

```shell
# 判断上一条命令是否执行成功
echo hello shell
if [ $? -eq 0 ];then
  echo 执行成功！
fi 

# 上方的脚步也可写为：
echo hello shell
if [[ $? == 0 ]];then
  echo 执行成功！
fi 
```

### 1.2 字符串判断

| 字符   | 意义                                        |  
|------|-------------------------------------------|
| =,== | 等于                                        |
| !=   | 不等于                                       |
| -z   | 判断字符长度是为0                                 |
| -n   | 判断字符长度不是为0                                |
| $    | 检测字符串是否不为空，不为空返回 true。    [ $a ] 返回 true。 |

> 注意：使用 `=` 作为条件判断时，等号左右要加上空格，否则会作为赋值语句

```shell
# 例1
str=hello
[ ${str} = "hello" ] && echo ${str} is hello

# 例1
[ ${str} == "hello" ] && echo ${str} is hello

# 例3 # 注意 [] 不支持拓展符号及正则，此处要使用 [[]]
[[ ${str} =~ ^h ]] && echo ${str} start with h

# 例4 # 变量为空好哦在为定义长度都是0
[ -z ${str} ] && echo ${str} lenth is zero.

# 例5
[ -n ${str} ] && echo ${str} lenth is not zero.

# 例6  判断字符串是否为空
[ ${str} ] && echo ${str} is not null

# 例7  获取字符串的长度
echo ${str} length is ${#str}
```

### 1.3 文件判断

| 字符       | 意义                                       | 简单示例                           |
|----------|------------------------------------------|--------------------------------|
| -b file  | 检测文件是否是块设备文件，如果是，则返回 true。               | [ -b $file ] 返回 false。         |
| -c file  | 检测文件是否是字符设备文件，如果是，则返回 true。              | [ -c $file ] 返回 false。         |
| -d file  | 检测文件是否是目录，如果是，则返回 true。                  | [ -d $file ] 返回 false。         |
| -e file  | 检测文件（包括目录）是否存在，如果是，则返回 true。             | [ -e $file ] 返回 true。          |
| -f file  | 检测文件是否是普通文件（既不是目录，也不是设备文件），如果是，则返回 true。 | [ -f $file ] 返回 true。          |
| -g file  | 检测文件是否设置了 SGID 位，如果是，则返回 true。           | [ -g $file ] 返回 false。         |
| -h file  | 检测文件是否存在且是连接符号文件，如果是，则返回 true。           | [ -g $file ] 返回 false。         |
| -k file  | 检测文件是否设置了粘着位(Sticky Bit)，如果是，则返回 true。   | [ -k $file ] 返回 false。         |
| -p file  | 检测文件是否是有名管道，如果是，则返回 true。                | [ -p $file ] 返回 false。         |
| -u file  | 检测文件是否设置了 SUID 位，如果是，则返回 true。           | [ -u $file ] 返回 false。         |
| -r file  | 检测文件是否可读，如果是，则返回 true。                   | [ -r $file ] 返回 true。          |
| -s file  | 检测文件是否为空（文件大小是否大于0），不为空返回 true。          | [ -s $file ] 返回 true。          |
| -S file  | 检测文件是否是Socket文件，是则返回 true。               | [ -S $file ] 返回 true。          |
| -w file  | 检测文件是否可写，如果是，则返回 true。                   | [ -w $file ] 返回 true。          |
| -x file  | 检测文件是否可执行，如果是，则返回 true。                  | [ -x $file ] 返回 true。          |
| -nt file | 左边文件比右边文件新返回 true。                       | [ $file1 -nt $file2 ] 返回 true。 |
| -ot file | 左边文件比右边文件旧返回 true。                       | [ $file1 -ot $file2 ] 返回 true。 |

```shell
file1=a.sh
file2=b.sh

[ $file2 -nt $file1 ] && echo  $file2 is new than $file1
[ $file1 -ot $file2 ] && echo  $file1 is old than $file2
```

### 1.4 成员判断

```shell
str="hello world. This is a shell script"
if [[ ${str} =~ "shell" ]]; then
    echo shell in ssentence: ${str}
fi
```

### 1.5 逻辑运算

逻辑的(and)与(or)  (not)
&& 逻辑的 AND 的意思, -a 也是这个意思，两个条件同时成立，为真。
|| 逻辑的 OR 的意思， -o 也是这个意思，两个条件一个成立，为真。
! 逻辑的 NOT 的意思,对条件去反值
> 注意： 使用 && 或 || 符号时，要使用 [[]]

## if 语句的分支结构

#### 1.单 if 分支结构

```shell
if condition;then 
    statement
fi
```

#### 2.if-else 分支结构

```shell
if condition ;then
    statement
else 
    statement
fi
```

#### 3.if-else-if 多分支嵌套结构

```shell
# 多分支
if condition1;then 
    statement
elif condition2;then 
    statement
elif condition3;then 
    statement
else 
    statement
fi

# 嵌套
if condition; then
    if condition;then 
        statement
    else 
        statement
    fi
else 
    statement
fi
```

#### 4.case 语句

```shell
case variable in
　　　　　mode1)
    statement1
    ;;
　　　　　mode2)
    statement2
    ;;
　　　　　mode3)
    statement3
    ;;
　　　　　*)
    default 
    ;;
esac
```

# while 语句

```shell
#!/bin/bash 
num=0 
while ((num<10)) 
do
 echo ${num} 
 ((num += 1)) 
done
  
num=0 
while [ ${num} -lt 10 ] 
do
 echo ${num} 
 let "i+=1"  # 新版本 bash 使用 let 关键字作为数学计算
done
exit 0
```

# shell 循环

## shell 循环有两种，while 和 for, until

### for 循环常见类型

```shell
# 方式1
for file in $(ls *.sh)  //for in格式是shell for的基本格式和js/python的for in类似 
do
    echo ${file}
done
  
# 方式2
for ((i=0;i<10;i++))    //注意是双小括号,由于受其他语言的影响,很容易搞错 
do
    echo -n $i 
done
  
# 方式3
for i in 0 1 2 3 4 5 6 7 8 9 
do
    echo -n $i 
done

# 方式4
for i in "0 1 2 3 4 5 6 7 8 9"  //这个和上面是有区别的，这个循环只循环了一次，双引号里面只是一个变量 可使用 seq生成序列
do
    echo -n $i 
done

# 方式5  生成序列，与方式3 一致
for i in `seq 1 9`
do
    echo $i
done
```

### while 循环常见类型

```shell
i=0 
while ((i<9)) 
do
    echo $i 
    ((i += 1)) 
done
  
i=0 
while [ $i -lt 9 ] 
do
    echo $i 
    let "i+=1"  
done
```

### until 循环常见类型

```shell
END_CONDITION=end 
until [ "$var1" = "$END_CONDITION" ] //读取的变量根设定的变量相等时退出循环，不然永远循环 
do
    echo "Input variable #1 "
    echo "($END_CONDITION to exit)"
    read var1 
    echo "variable #1 = $var1"
    echo
done 
```

# grep 命令使用

[usage](#usage)

### 参数及意义

| 参数                                    | 意义                                                    |
|---------------------------------------|-------------------------------------------------------|
| -a 或 --text :                         | 不要忽略二进制的数据。                                           |
| -A<显示行数> 或 --after-context=<显示行数> :   | 除了显示符合范本样式的那一列之外，并显示该行之后的内容。                          |
| -b 或 --byte-offset :                  | 在显示符合样式的那一行之前，标示出该行第一个字符的编号。                          |
| -B<显示行数> 或 --before-context=<显示行数> :  | 除了显示符合样式的那一行之外，并显示该行之前的内容。                            |
| -c 或 --count :                        | 计算符合样式的列数。                                            |
| -C<显示行数> 或 --context=<显示行数>或-<显示行数> : | 除了显示符合样式的那一行之外，并显示该行之前后的内容。                           |
| -d <动作> 或 --directories=<动作> :        | 当指定要查找的是目录而非文件时，必须使用这项参数，否则grep指令将回报信息并停止动作。          |
| -e<范本样式> 或 --regexp=<范本样式> :          | 指定字符串做为查找文件内容的样式。                                     |
| -E 或 --extended-regexp :              | 将样式为延伸的正则表达式来使用。                                      |
| -f<规则文件> 或 --file=<规则文件> :            | 指定规则文件，其内容含有一个或多个规则样式，让grep查找符合规则条件的文件内容，格式为每行一个规则样式。 |
| -F 或 --fixed-regexp :                 | 将样式视为固定字符串的列表。                                        |
| -G 或 --basic-regexp :                 | 将样式视为普通的表示法来使用。                                       |
| -h 或 --no-filename :                  | 在显示符合样式的那一行之前，不标示该行所属的文件名称。                           |
| -H 或 --with-filename :                | 在显示符合样式的那一行之前，表示该行所属的文件名称。                            |
| -i 或 --ignore-case :                  | 忽略字符大小写的差别。                                           |
| -l 或 --file-with-matches :            | 列出文件内容符合指定的样式的文件名称。                                   |
| -L 或 --files-without-match :          | 列出文件内容不符合指定的样式的文件名称。                                  |
| -n 或 --line-number :                  | 在显示符合样式的那一行之前，标示出该行的列数编号。                             |
| -o 或 --only-matching :                | 只显示匹配PATTERN 部分。                                      |
| -q 或 --quiet或--silent :               | 不显示任何信息。                                              |
| -r 或 --recursive :                    | 此参数的效果和指定"-d recurse"参数相同。                            |
| -s 或 --no-messages :                  | 不显示错误信息。                                              |
| -v 或 --invert-match :                 | 显示不包含匹配文本的所有行。                                        |
| -V 或 --version :                      | 显示版本信息。                                               |
| -w 或 --word-regexp :                  | 只显示全字符合的列。                                            |
| -x --line-regexp :                    | 只显示全列符合的列。                                            |
| -y :                                  | 此参数的效果和指定"-i"参数相同。                                    |

## usage

[go top](#grep-命令使用)

# sed 命令使用

### 1. 输出

```shell
sed -n '5p' file # 输出第5行
sed -n '5,9p' file # 输出第5-9行

# 正则搜索输出
sed -n '/com/p' file  # 输出包含 com 内容的行
```

### 2. 删除

```shell
sed [-i] '5d' file # 删除第5行
sed [-i] '2,5d' file # 删除第2-5行
sed [-i] '5,$d' file # 删除第5到最后的行

# 正则搜索输出
sed '/com/d' file  # 删除包含 com 内容的行，输出其他行内容
```

### 3. 新增 i 前面新增一行

```shell
sed [-i] '2i new line' file # 第2行前新增一行，即原第二行变成第三行
```

### 4. 新增 a 后面新增一行

```shell
sed [-i] '2a new line' file # 第2行后新增一行，即原第三行变成第四行
```

### 5. 取代 c 多行变成一行

```shell
sed '3,8c new modify line' file  # 3-8行(包含3，8行)修改成 new modify line
```

### 6. 修改

```shell
sed -e 's/con/com/g' file

sed -i 's/\.$/\!/g' file # 将每一行结尾 . 则换成 !

# 正则搜索输出
sed -n 's/com/""/' file  # 输出包含 com 内容的行
```

# awk 命令使用

### awk指令是由模式，动作，或者模式和动作的组合组成

+ 模式既pattern,可以类似理解成sed的模式匹配，可以由表达式组成，也可以是两个正斜杠之间的正则表达式。比如NR==1，这就是模式，可以把他理解为一个条件。
+ 动作即action，是由在大括号里面的一条或多条语句组成，语句之间使用分号隔开。

##### 参数及一些解释

+ Pattern和{Action}需要用单引号引起来，防止shell作解释。
+ Pattern是可选的。如果不指定，awk将处理输入文件中的所有记录。如果指定一个模式，awk则只处理匹配指定的模式的记录。
+ {Action}为awk命令，可以是但个命令，也可以多个命令。整个Action（包括里面的所有命令）都必须放在{ 和 }之间。
+ Action必须被{ }包裹，没有被{ }包裹的就是Patern
+ file要处理的目标文件

### 基本的模式和动作

```awk
[root@dveng ~]# awk -F ":" 'NR>=2 && NR<=6{print NR,$1}' /etc/passwd
2 bin
3 daemon
4 adm
5 lp
6 sync
命令说明：
-F 指定分隔符为冒号，相当于以“：”为菜刀，进行字段的切割。
NR>=2 && NR<=6：这部分表示模式，是一个条件，表示取第2行到第6行。
{print NR,$1}：这部分表示动作，表示要输出NR行号和$1第一列。
```

### 只有模式

```awk
[root@dveng ~]# awk -F ":" 'NR>=2&&NR<=6' /etc/passwd
bin:x:1:1:bin:/bin:/sbin/nologin
daemon:x:2:2:daemon:/sbin:/sbin/nologin
adm:x:3:4:adm:/var/adm:/sbin/nologin
lp:x:4:7:lp:/var/spool/lpd:/sbin/nologin
sync:x:5:0:sync:/sbin:/bin/sync

命令说明：
-F指定分隔符为冒号
NR>=2&&NR<=6这部分是条件，表示取第2行到第6行。
但是这里没有动作，这里大家需要了解如果只有条件（模式）没有动作，awk默认输出整行
```

### 只有动作

```awk
[root@dveng ~]# awk -F ":" '{print NR,$1}' /etc/passwd
1 root
2 bin
3 daemon
4 adm
5 lp
6 sync
7 shutdown
8 halt
9 mail
10 uucp
以下省略....

命令说明：
-F指定分隔符为冒号
这里没有条件，表示对每一行都处理
{print NR,$1}表示动作，显示NR行号与$1第一列
这里要理解没有条件的时候，awk会处理每一行。
```

### 多个模式和动作

```awk
[root@dveng ~]# awk -F ":" 'NR==1{print NR,$1}NR==2{print NR,$NF}' /etc/passwd
1 root
2 /sbin/nologin

命令说明：
-F指定分隔符为冒号
这里有多个条件与动作的组合
NR==1表示条件，行号（NR）等于1的条件满足的时候，执行{print NR,$1}动作，输出行号与第一列。
NR==2表示条件，行号（NR）等于2的条件满足的时候，执行{print NR,$NF}动作，输出行号与最后一列（$NF）
```
