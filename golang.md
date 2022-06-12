# golang

+ [golang-数据类型](#golang-数据类型)  
+ [golang-条件语句](#golang-条件语句)  
+ [golang-循环](#golang-循环)  
+ [golang-函数](#golang-函数)  
+ [golang 正则表达式](#golang-正则表达式)  
+ [golang-文件读写](#golang-文件读写)  
+ [golang-目录操作](#golang-目录操作)  
+ [golang-内置库](#golang-内置库)  
  + [io/ioutil 库](#golang-内置库-ioioutil-库)
  + [os 库](#golang-内置库-os)
  + [path/filepath 库](#golang-内置库-path)
  + [regexp 库](#golang-regexp-库)
  + [strconv 库](#golang-内置库-strconv)
  + [strings 库](#golang-内置库-strings)
  + [testing 库](#golang-内置库-testing)
  + [time 库](#golang-内置库-time)

# golang 数据类型

<br />

## Go 的基本类型有

#### 布尔型  bool  

#### 字符串  string

#### 整型  int  int8  int16  int32  int64

#### 无符号整型 uint uint8 uint16 uint32 uint64 uintptr

#### byte // uint8 的别名

#### rune // int32 的别名 // 表示一个 Unicode 码点

#### 浮点型  float32 float64

#### 复数  complex64 complex128

<br />

### 没有明确初始值的变量声明会被赋予它们的 零值

> 零值是：  
数值类型为 0，  
布尔类型为 false，  
字符串为 ""（空字符串）。
......  
[回到顶部](#golang)  
......  

# golang 条件语句

### Go 的 if 语句与 for 循环类似，表达式外无需小括号 ( ) ，而大括号 { } 则是必须的

```golang
package main

import (
 "fmt"
 "math"
)

func sqrt(x float64) string {
 if x < 0 {
  return sqrt(-x) + "i"
 }
 return fmt.Sprint(math.Sqrt(x))
}

func main() {
 fmt.Println(sqrt(2), sqrt(-4))
}
```

### if 的简短语句

同 for 一样， if 语句可以在条件表达式前执行一个简单的语句。  
该语句声明的变量作用域仅在 if 之内。
> 即先赋值在进入条件语句，复制语句仅在条件语句`(if-else)`内生效

```golang
package main

import (
 "fmt"
 "math"
)

func pow(x, n, lim float64) float64 {
 if v := math.Pow(x, n); v < lim {
  return v
 }
 return lim
}

func main() {
 fmt.Println(
  pow(3, 2, 10),
  pow(3, 3, 20),
 )
}
```

......  
[回到顶部](#golang)  
......  

# golang 循环

## Go 只有一种循环结构：for 循环

基本的 for 循环由三部分组成，它们用分号隔开：

1. 初始化语句：在第一次迭代前执行
2. 条件表达式：在每次迭代前求值
3. 后置语句：在每次迭代的结尾执行  
   4.初始化语句通常为一句短变量声明，该变量声明仅在 for 语句的作用域中可见。

> 初始化语句和后置语句是可选的。

一旦条件表达式的布尔值为 false，循环迭代就会终止。

> 注意：和 C、Java、JavaScript 之类的语言不同，Go 的 for 语句后面的三个构成部分外没有小括号， 大括号 { } 则是必须的。

```golang
package main

import "fmt"

func main() {
 sum := 0
 for i := 0; i < 10; i++ {
  sum += i
 }
 fmt.Println(sum)
}
```

### 用作while 使用

**此时可以去掉分号，因为 C 的 while 在 Go 中也叫做 for。**

```golang
package main

import "fmt"

func main() {
 sum := 1
 for sum < 1000 {
  sum += sum
 }
 fmt.Println(sum)
}
```

# golang 函数

......  
[回到顶部](#golang)  
......  

# golang 正则表达式

```golang
# 示例，匹配电子邮件 及字符
package main

import (
 "fmt"
 "regexp"
)

const text = "which can be used to provide project-specific argument overrides."
const text2 = "my email is abc@def.com"

func main() {
 re := regexp.MustCompile("[a-zA-Z0-9]+@.+\\..+")
 re1 := regexp.MustCompile("\\bp[a-z]+\\b")
 match := re.FindString(text2)
 match2 := re1.FindString(text)
 match3 := re1.FindAllString(text,-1)
 fmt.Println(match)
 fmt.Println(match2)
 fmt.Println(match3)
}
```

......  
[回到顶部](#golang)  
......  

# golang 文件读写

#### [目录操作](directory.md)

### 1. 打开文件

```golang
package main

import (
 "fmt"
 "os"
)

func main() {
 file, err := os.Open("./a.txt")
 if err != nil {
  fmt.Printf("open file fail, err:%v\n", err)
  return
 }
 fmt.Println("open file success.")
 defer file.Close()
}
```

### 2. 读取文件内容

##### 1. 使用 os 库 和切片读取文件

```golang
package main

import (
 "fmt"
 "os"
)

func main() {
 file, err := os.Open("./a.txt")
 if err != nil {
  fmt.Printf("open file fail, err:%v\n", err)
  return
 }
 fmt.Println("open file success.")
 defer file.Close()
 
 var tmp = make([]byte, 128)
 size, err := file.Read(tmp)
 if err != nil {
  fmt.Printf("read file fail, err:%v\n", err)
  return
 }

 fmt.Printf("read file success, size is %d.\n", size)
 fmt.Println(string(tmp))
}
```

```golang
// 文件太大时循环读取
package main

import (
 "fmt"
 "os"
)

func main() {
 file, err := os.Open("./a.txt")
 if err != nil {
  fmt.Printf("open file fail, err:%v\n", err)
  return
 }
 fmt.Println("open file success.")
 defer file.Close()
 
  for {
  var tmp = make([]byte, 128)
  size, err := file.Read(tmp)
  if err == io.EOF { // 读取到文件结尾
   fmt.Println(string(tmp))
   return
  }
  if err != nil {
   fmt.Printf("read file fail, err:%v\n", err)
   return
  }

  fmt.Printf("read file success, size is %d.\n", size)
  fmt.Println(string(tmp))
 }
}
```

##### 2. 使用 ioutil 库 和切片读取文件

```golang
package main

import (
 "fmt"
 "io/ioutil"
)

func main() {
 data, err := ioutil.ReadFile("./a.txt")
 if err != nil {
  fmt.Println(err)
 }
 fmt.Print(string(data))
}
```

##### 3. 使用 bufio 库读取文件

```golang
package main

import (
 "bufio"
 "fmt"
 "io"
 "os"
)

func main() {
 file, err := os.Open("./a.txt")
 if err != nil {
  fmt.Printf("open file fail, err:%v\n", err)
  return
 }
 fmt.Println("open file success.")
 defer file.Close()

 reader := bufio.NewReader(file)
 for {
  line,err:=reader.ReadString('\n')
  if err == io.EOF { // 读取到文件结尾
   fmt.Println(string(line))
   return
  }
  if err != nil {
   fmt.Println(err)
  }

  // if it was successful in reading the file then
  // print out the contents as a string
  fmt.Print(line)
 }
}
```

### 3. 写入文件内容

**打开文件方式**  

| 模式          | 意义  |
|-------------|-----|
| os.O_CREATE | 创建  |
| os.O_WRONLY | 只写  |
| os.O_APPEND | 追加  |
| os.O_RDONLY | 只读  |
| os.O_RWRD   | 读写  |
| os.O_TRUNC  | 清空  |

##### 1. 直接写入 使用 io/ioutil 库

```golang
package main

import (
 "fmt"
 "io/ioutil"
)

func main() {
 data := []byte("Study golang make me happy.\n")
 err := ioutil.WriteFile("./b.txt", data, 0777)
 
 if err != nil {
  fmt.Println(err)
 }
}
```

##### 2. 直接写入,使用 bufio 库

```golang
package main

import (
 "bufio"
 "fmt"
 "os"
)

func main() {
 data := "new data that wasn't there originally\n"

 file, err := os.OpenFile("b.txt", os.O_APPEND|os.O_WRONLY, 0600)
 if err != nil {
  fmt.Printf("open file fail, err:%v\n", err)
  return
 }
 defer file.Close()

 write := bufio.NewWriter(file)
 write.WriteString(data)
 write.Flush()
}
```

##### 3. 追加写入

```golang
package main

import (
 "fmt"
 "os"
)

func main() {
 data := "new contents lines\n"

 f, err := os.OpenFile("b.txt", os.O_APPEND|os.O_WRONLY, 0600)
 if err != nil {
  panic(err)
 }
 defer f.Close()

 if _, err = f.WriteString(data); err != nil {
  panic(err)
 }
}
```

......  
[回到顶部](#golang)  
......  

# golang 目录操作

### 获取当前目录

 使用os库的 os.Getwd() 方法

```golang
package main

import (
 "fmt"
 "os"
)

func main() {
 pwd, _ := os.Getwd()
 fmt.Println(pwd)
}
```

### 获取当前目录下的文件及目录

```golang
package main

import (
 "fmt"
 "os"
)

func main() {
 pwd, _ := os.Getwd()
 fmt.Println(pwd)
 
 fileList,err:=ioutil.ReadDir(pwd)
 if err!=nil{
  fmt.Printf("error,%v\n",err)
  return
 }
 fmt.Println(len(fileList))
 for i:=range fileList{
  fmt.Println(fileList[i].Name())
 }
}
```

### 获取当前目录下的所有文件及目录

```golang
package main

import (
 "fmt"
 "os"
 "path/filepath"
)

func main() {
 pwd, _ := os.Getwd()
 fmt.Println(pwd)
 
 filepath.Walk(pwd,func(path string, info os.FileInfo, err error) error {
  fmt.Println(path)
  fmt.Println(info.Name())
  return nil
 })
}
```

### 新建目录

```golang
package main

import (
    "os"
    "fmt"
)

func main() {
    err := os.Mkdir('./demo', 0666)  //当前目录新建demo目录
    if err != nil {
        fmt.Println(err)
    }
    
    err := os.MkdirAll("./dir1/dir2/dir3", 0666) //当前目录新建多级目录
    if err != nil {
        fmt.Println(err)
    }
}
```

### 文件拷贝复制

```golang
package main

import (
 "fmt"
 "io/ioutil"
)

func main() {
 src := "./a.txt"
 dst := "./c.txt"
 err := copy(src, dst)
 if err != nil {
  fmt.Println(err)
 } else {
  fmt.Println("复制文件成功")
 }
}

func copy(src string, dst string) (err error) {
 byteStr, err1 := ioutil.ReadFile(src)
 if err1 != nil {
  return err1
 }
 err2 := ioutil.WriteFile(dst, byteStr, 006)
 if err2 != nil {
  return err2
 }
 return nil
}
```

```golang
package main

import (
 "fmt"
 "os"
 "io"
 "io/ioutil"
)

func main() {
 src := "./a.txt"
 dst := "./d.txt"
 err := copy(src, dst)
 if err != nil {
  fmt.Println(err)
 } else {
  fmt.Println("复制文件成功")
 }
}


func copy(src string, dst string) (err error) {
    srcFile, err1 := os.Open(src)
    //关闭文件流，防止内存泄露
    defer srcFile.Close()
    dstFile, err2 := os.OpenFile(dst, os.O_CREATE|os.O_WRONLY, 0666)
    defer dstFile.Close()
    if err1 != nil {
        return err1
    }
    if err2 != nil {
        return err2
    }
    var tempSlice = make([]byte, 128)
    // srcFile.Read(tempSlice)
    for {
        //边读边写
        //读取
        n1, err := srcFile.Read(tempSlice)
        //如果读取完毕，跳出for循环
        if err == io.EOF {
            break
        }
        if err != nil {
            return err
        }
        //写入
        if _, err := dstFile.Write(tempSlice[:n1]); err != nil {
            return err
        }
    }
    return nil
}
```

### 删除文件或目录

```golang
package main

import (
 "fmt"
 "os"
)

func main() {
    err := os.Remove("file.txt") //  删除文件
    if err != nil {
        fmt.Println(err)
    }
    
    err := os.Remove("./demo") // 删除目录
    if err != nil {
        fmt.Println(err)
    }
    
    err := os.RemoveAll("dir") // 
    if err != nil {
        fmt.Println(err)
    }
}
```

# golang 内置库

# golang 内置库 io/ioutil 库

## io 常用函数

#### 1. func Copy(dst Writer, src Reader) (written int64, err error) // 从 src 复制到 dst，直到在 src 上达到 EOF 或发生错误

```golang
package main

import (
 "io"
 "log"
 "os"
 "strings"
)

func main() {
 r := strings.NewReader("some io.Reader stream to be read\n")

 if _, err := io.Copy(os.Stdout, r); err != nil {
  log.Fatal(err)
 }
}
```

#### 2. func CopyBuffer(dst Writer, src Reader, buf []byte) (written int64, err error) // CopyBuffer 与 Copy 相同，只是它暂存提供的缓冲区（如果需要），而不是分配临时缓冲区。如果 buf 为 nil，则分配一个;否则，如果它的长度为零，CopyBuffer就会惊慌失措。  如果 src 实现 WriterTo 或 dst 实现 ReaderFrom，则不会使用 buf 来执行复制

```golang
package main

import (
 "io"
 "log"
 "os"
 "strings"
)

func main() {
 r1 := strings.NewReader("first reader\n")
 r2 := strings.NewReader("second reader\n")
 buf := make([]byte, 8)

 // buf is used here...
 if _, err := io.CopyBuffer(os.Stdout, r1, buf); err != nil {
  log.Fatal(err)
 }

 // ... reused here also. No need to allocate an extra buffer.
 if _, err := io.CopyBuffer(os.Stdout, r2, buf); err != nil {
  log.Fatal(err)
 }
}
```

#### 3. func ReadAll(r Reader) ([]byte, error) // ReadAll 从 r 读取，直到出现错误或 EOF，并返回它读取的数据。成功的调用返回 err == nil，而不是 err == EOF。由于 ReadAll 被定义为从 src 读取直到 EOF，因此它不会将读取中的 EOF 视为要报告的错误

```golang
package main

import (
 "fmt"
 "io"
 "log"
 "strings"
)

func main() {
 r := strings.NewReader("Go is a general-purpose language designed with systems programming in mind.")

 b, err := io.ReadAll(r)
 if err != nil {
  log.Fatal(err)
 }
 fmt.Printf("%s", b) // 
}
```

#### 4. func WriteString(w Writer, s string) (n int, err error) // WriteString 将字符串 s 的内容写入 w，w 接受一段字节。如果 w 实现 StringWriter，则直接调用其 WriteString 方法。否则，w.Write 只调用一次

```golang
package main

import (
 "io"
 "log"
 "os"
)

func main() {
 if _, err := io.WriteString(os.Stdout, "Hello World"); err != nil {
  log.Fatal(err)
 }
}
```

[io usage](https://pkg.go.dev/io)

......  
[回到顶部](#golang)  
......  

......  
[回到顶部](#golang)  
......  

# io/ioutil 库常用函数

#### 1. func NopCloser(r io.Reader) io.ReadCloser // NopCloser 返回一个 ReadCloser，其中包含一个 no-op Close 方法，包装提供的 Reader r。   从Go 1.16开始，这个函数只调用io。NopCloser

#### 2. func ReadAll(r io.Reader) ([]byte, error) // ReadAll 从 r 读取，直到出现错误或 EOF，并返回它读取的数据。成功的调用返回 err == nil，而不是 err == EOF。由于 ReadAll 被定义为从 src 读取直到 EOF，因此它不会将读取中的 EOF 视为要报告的错误。从Go 1.16开始，这个函数只调用io

```golang
package main

import (
 "fmt"
 "io/ioutil"
 "log"
 "strings"
)

func main() {
 r := strings.NewReader("Go is a general-purpose language designed with systems programming in mind.")

 b, err := ioutil.ReadAll(r)
 if err != nil {
  log.Fatal(err)
 }
 fmt.Printf("%s", b)
}
```

#### 3. func ReadDir(dirname string) ([]os.FileInfo, error) // ReadDir 读取由 dirname 命名的目录，并返回 fs 列表。目录内容的文件信息，按文件名排序。如果读取目录时出错，ReadDir 不会随错误一起返回任何目录条目。  从Go 1.16开始，os.ReadDir 是一个更高效、更正确的选择：它返回 fs 列表。DirEntry 而不是 fs。FileInfo，在读取目录的过程中出现错误时，它会返回部分结果

```golang
package main

import (
 "fmt"
 "io/ioutil"
 "log"
)

func main() {
 files, err := ioutil.ReadDir(".")
 if err != nil {
  log.Fatal(err)
 }

 for _, file := range files {
  fmt.Println(file.Name())
 }
}
```

#### 4. func ReadFile(filename string) ([]byte, error) // ReadFile 读取按文件名命名的文件并返回内容。成功的调用返回 err == nil，而不是 err == EOF。由于 ReadFile 读取整个文件，因此它不会将读取中的 EOF 视为要报告的错误。  从Go 1.16开始，这个函数只调用os。读取文件

```golang
package main

import (
 "fmt"
 "io/ioutil"
 "log"
)

func main() {
 content, err := ioutil.ReadFile("testdata/hello")
 if err != nil {
  log.Fatal(err)
 }
 fmt.Printf("File contents: %s", content)
}
```

#### 5. func TempDir(dir, prefix string) (name string, err error) // TempDir 在目录目录中创建一个新的临时目录。目录名称是通过采用模式并将随机字符串应用于末尾来生成的。如果模式包含“*”，则随机字符串将替换最后一个“*”。TempDir 返回新目录的名称。如果 dir 是空字符串，TempDir 将使用临时文件的默认目录（请参阅 os.TempDir）。同时调用 TempDir 的多个程序不会选择同一目录。调用方负责在不再需要时删除该目录。  从Go 1.17开始，这个函数只调用os。MkdirTemp

```golang
package main

import (
 "io/ioutil"
 "log"
 "os"
 "path/filepath"
)

func main() {
 content := []byte("temporary file's content")
 dir, err := ioutil.TempDir("", "example")
 if err != nil {
  log.Fatal(err)
 }

 defer os.RemoveAll(dir) // clean up

 tmpfn := filepath.Join(dir, "tmpfile")
 if err := ioutil.WriteFile(tmpfn, content, 0666); err != nil {
  log.Fatal(err)
 }
}
```

#### 6. func TempFile(dir, pattern string) (f *os.File, err error) //TempFile 在目录目录中创建一个新的临时文件，打开该文件进行读取和写入，并返回生成的*os。文件。文件名是通过采用模式并在末尾添加一个随机字符串来生成的。如果模式包含“*”，则随机字符串将替换最后一个“*”。如果 dir 是空字符串，TempFile 将使用临时文件的默认目录（请参阅 os.TempDir）。同时调用 TempFile 的多个程序不会选择同一个文件。调用方可以使用 f.Name（） 查找文件的路径名。调用方有责任在不再需要时删除该文件。  从Go 1.17开始，这个函数只调用os。创建Temp

```golang
package main

import (
 "io/ioutil"
 "log"
 "os"
)

func main() {
 content := []byte("temporary file's content")
 tmpfile, err := ioutil.TempFile("", "example")
 if err != nil {
  log.Fatal(err)
 }

 defer os.Remove(tmpfile.Name()) // clean up

 if _, err := tmpfile.Write(content); err != nil {
  log.Fatal(err)
 }
 if err := tmpfile.Close(); err != nil {
  log.Fatal(err)
 }
}
```

#### 7. func WriteFile(filename string, data []byte, perm os.FileMode) error // WriteFile 将数据写入按文件名命名的文件。如果该文件不存在，WriteFile将使用perm权限（在umask之前）创建它;否则，WriteFile 会在写入之前截断它，而不更改权限。  从Go 1.16开始，这个函数只调用os。写入文件

```golang
package main

import (
 "io/ioutil"
 "log"
)

func main() {
 message := []byte("Hello, Gophers!")
 err := ioutil.WriteFile("hello", message, 0644)
 if err != nil {
  log.Fatal(err)
 }
}
```

[io/ioutil usage](https://pkg.go.dev/io/ioutil)

# golang 内置库 os

## 常用函数

1. func Getwd() (dir string, err error) // 获取当前目录
2. func Chdir(dir string) error // 修改工作目录为dir
3. func Chmod(name string, mode FileMode) error // 修改name文件或文件夹的权限（对应linux的chmod命令）
4. func Chown(name string, uid, gid int) error // 修改name文件或文件夹的用户和组（对应linux的chmod命令）
5. func Chtimes(name string, atime time.Time, mtime time.Time) error // 修改文件的访问时间
6. func Mkdir(name string, perm FileMode) error // 使用指定的权限和名称创建一个文件夹（对于linux的mkdir命令）
7. func MkdirAll(path string, perm FileMode) error // 使用指定的权限和名称创建一个文件夹，并自动创建父级目录（对于linux的mkdir -p目录）
8. func ReadFile(name string) ([]byte, error)  // 读取文件并返回文件内容
9. func Remove(name string) error // 删除指定的文件夹或者目录 ,不能递归删除，只能删除一个空文件夹或一个文件（对应linux的 rm命令）
10. func RemoveAll(path string) error // 递归删除文件夹或者文件（对应linux的rm -rf命令）
11. func Rename(oldpath, newpath string) error // 修改一个文件或文件夹的文字（对应linux的mv命令）
12. func WriteFile(name string, data []byte, perm FileMode) error  //将数据写入命名文件，并在必要时创建该文件。如果该文件不存在，WriteFile将使用perm权限（在umask之前）创建它

[os usage](https://pkg.go.dev/os)

# golang 内置库 path

## 常用函数

### 1. func Base(path string) string // 返回路径的最后一个元素

### 2. func Clean(path string) string // 返回同目录的最短路径

### 3. func Dir(path string) string // 返回路径中目录部分

### 4. func Ext(path string) string // 返回路径中扩展部分

### 5. func IsAbs(path string) bool // 判断是否是一个绝对路径

### 6. func Join(elem ...string) string // 将多个字符串合并为一个路径

### 7. func Match(pattern, name string) (matched bool, err error) // 正则是否匹配路径（shell 文件名匹配）

### 8. func Split(path string) (dir, file string) // 将路径分割为路径和文件名

[path usage](https://pkg.go.dev/path)

<br />
<br />
<br />

# golang 内置库 path/filepath

## 常用函数

### 1. filepath.Separator // 预定义变量，表示路径分隔符 /

### 2. filepath.ListSeparator // 预定义变量，表示环境变量分隔符

### 3. func Abs(path string) (string, error) // 返回path 相对当前路径的绝对路径

### 4. func Base(path string) string // 返回路径的文件或目录名

```golang
package main

import (
 "fmt"
 "path/filepath"
)

func main() {
 fmt.Println("On Unix:")
 fmt.Println(filepath.Base("/foo/bar/baz.js")) //  baz.js
 fmt.Println(filepath.Base("/foo/bar/baz"))  // baz
 fmt.Println(filepath.Base("/foo/bar/baz/"))   // dev.txt
 fmt.Println(filepath.Base("dev.txt"))    // baz.js
 fmt.Println(filepath.Base("../todo.txt"))  //   todo.txt
 fmt.Println(filepath.Base(".."))    // ..
 fmt.Println(filepath.Base("."))    // .
 fmt.Println(filepath.Base("/"))    //  /
 fmt.Println(filepath.Base(""))  // .
}
```

### 5. func Clean(path string) string // 返回path 的最短路径

### 6. func Dir(path string) string // 返回文件的路径

```golang
package main

import (
 "fmt"
 "path/filepath"
)

func main() {
 fmt.Println("On Unix:")
 fmt.Println(filepath.Dir("/foo/bar/baz.js"))  ///foo/bar
 fmt.Println(filepath.Dir("/foo/bar/baz"))  // /foo/bar
 fmt.Println(filepath.Dir("/foo/bar/baz/")) // /foo/bar/baz
 fmt.Println(filepath.Dir("/dirty//path///"))  // /dirty//path
 fmt.Println(filepath.Dir("dev.txt"))  // .
 fmt.Println(filepath.Dir("../todo.txt")) // ..
 fmt.Println(filepath.Dir("..")) // .
 fmt.Println(filepath.Dir(".")) // .
 fmt.Println(filepath.Dir("/")) // /
 fmt.Println(filepath.Dir("")) // .
}
```

### 7. func EvalSymlinks(path string) (string, error) // 返回软链指向的路径

### 8. func FromSlash(path string) string // / 替换为路径分隔符

### 9. func IsAbs(path string) bool // 检查路径是否是绝对路径

### 10. func Rel(basepath, targpath string) (string, error) // 返回targpath 相对 basepath路径

### 11. func VolumeName(path string) string // 返回路径最前面的卷名

### 12. func Split(path string) (dir, file string) // 拆分紧跟在最后一个分隔符之后的路径，将其分隔为目录和文件名组件

```golang
package main

import (
 "fmt"
 "path/filepath"
)

func main() {
 paths := []string{
  "/home/arnie/amelia.jpg",
  "/mnt/photos/",
  "rabbit.jpg",
  "/usr/local//go",
 }
 fmt.Println("On Unix:")
 for _, p := range paths {
  dir, file := filepath.Split(p)
  fmt.Printf("input: %q\n\tdir: %q\n\tfile: %q\n", p, dir, file)
 }
}
```

### 13. func SplitList(path string) []string // 分隔环境变量里面的路径

```golang
package main

import (
 "fmt"
 "path/filepath"
)

func main() {
 fmt.Println("On Unix:", filepath.SplitList("/a/b/c:/usr/bin"))
}
```

### 14. func ToSlash(path string) string // 路径分隔符替换为 /

### 15. func Walk(root string, fn WalkFunc) error // 遍历 root 目录下的文件树，为树中的每个文件或目录（包括根目录）调用 fn

```golang
//go:build !windows && !plan9

package main

import (
 "fmt"
 "io/fs"
 "os"
 "path/filepath"
)

func prepareTestDirTree(tree string) (string, error) {
 tmpDir, err := os.MkdirTemp("", "")
 if err != nil {
  return "", fmt.Errorf("error creating temp directory: %v\n", err)
 }

 err = os.MkdirAll(filepath.Join(tmpDir, tree), 0755)
 if err != nil {
  os.RemoveAll(tmpDir)
  return "", err
 }

 return tmpDir, nil
}

func main() {
 tmpDir, err := prepareTestDirTree("dir/to/walk/skip")
 if err != nil {
  fmt.Printf("unable to create test dir tree: %v\n", err)
  return
 }
 defer os.RemoveAll(tmpDir)
 os.Chdir(tmpDir)

 subDirToSkip := "skip"

 fmt.Println("On Unix:")
 err = filepath.Walk(".", func(path string, info fs.FileInfo, err error) error {
  if err != nil {
   fmt.Printf("prevent panic by handling failure accessing a path %q: %v\n", path, err)
   return err
  }
  if info.IsDir() && info.Name() == subDirToSkip {
   fmt.Printf("skipping a dir without errors: %+v \n", info.Name())
   return filepath.SkipDir
  }
  fmt.Printf("visited file or dir: %q\n", path)
  return nil
 })
 if err != nil {
  fmt.Printf("error walking the path %q: %v\n", tmpDir, err)
  return
 }
}
```

### 16. func WalkDir(root string, fn fs.WalkDirFunc) error // 同上，但效率比上高，避免了调用 os

> WalkDir does not follow symbolic links.

<br />
<br />
<br />

[filepath usage](https://pkg.go.dev/path/filepath)

# golang regexp 库

#### 1. func Match(pattern string, b []byte) (matched bool, err error) // Match 报告字节切片 b 是否包含正则表达式模式的任何匹配项。更复杂的查询需要使用编译和完整的正则表达式接口

```golang
package main

import (
 "fmt"
 "regexp"
)

func main() {
 matched, err := regexp.Match(`foo.*`, []byte(`seafood`))
 fmt.Println(matched, err)
 matched, err = regexp.Match(`bar.*`, []byte(`seafood`))
 fmt.Println(matched, err)
 matched, err = regexp.Match(`a(b`, []byte(`seafood`))
 fmt.Println(matched, err)

}
```

#### 2. func MatchReader(pattern string, r io.RuneReader) (matched bool, err error) // MatchReader 报告 RuneReader 返回的文本是否包含与正则表达式模式的任何匹配项。更复杂的查询需要使用编译和完整的正则表达式接口

#### 3. func MatchString(pattern string, s string) (matched bool, err error) // MatchString 报告字符串 s 是否包含正则表达式模式的任何匹配项。更复杂的查询需要使用编译和完整的正则表达式接口

#### 4. func QuoteMeta(s string) string // QuoteMeta 返回一个字符串，该字符串转义参数文本内的所有正则表达式元字符;返回的字符串是与文本文本匹配的正则表达式

```golang
package main

import (
 "fmt"
 "regexp"
)

func main() {
 fmt.Println(regexp.QuoteMeta(`Escaping symbols like: .+*?()|[]{}^$`))
}
// Escaping symbols like: \.\+\*\?\(\)\|\[\]\{\}\^\$
```

#### 5. func Compile(expr string) (*Regexp, error) // 编译将分析正则表达式，如果成功，则返回可用于与文本匹配的正则表达式对象

#### 6. func MustCompile(str string) *Regexp // MustCompile 类似于编译，但如果表达式无法解析，则会崩溃。它简化了保存已编译正则表达式的全局变量的安全初始化

#### 7. func (re *Regexp) Find(b []byte) []byte // Find 返回一个切片，其中包含正则表达式 b 中最左边匹配项的文本。返回值为 nil 表示不匹配

```golang
package main

import (
 "fmt"
 "regexp"
)

func main() {
 re := regexp.MustCompile(`foo.?`)
 fmt.Printf("%q\n", re.Find([]byte(`seafood fool`))) // food
}
```

#### 8. func (re *Regexp) FindAll(b []byte, n int) [][]byte // FindAll是Find的“All”版本;它返回表达式的所有连续匹配项的切片，如包注释中的“All”描述所定义。返回值为 nil 表示不匹配

```golang
package main

import (
 "fmt"
 "regexp"
)

func main() {
 re := regexp.MustCompile(`foo.?`)
 fmt.Printf("%q\n", re.FindAll([]byte(`seafood fool`), -1)) // ["food" "fool"]
}
```

#### 9. func (re *Regexp) FindAllString(s string, n int) []string // FindAllString是FindString的“All”版本;它返回表达式的所有连续匹配项的切片，如包注释中的“All”描述所定义。返回值为 nil 表示不匹配

```golang
package main

import (
 "fmt"
 "regexp"
)

func main() {
 re := regexp.MustCompile(`a.`)
 fmt.Println(re.FindAllString("paranormal", -1))
 fmt.Println(re.FindAllString("paranormal", 2))
 fmt.Println(re.FindAllString("graal", -1))
 fmt.Println(re.FindAllString("none", -1))
}
```

#### 10. func (re *Regexp) FindSubmatch(b []byte) [][]byte // FindSubmatch 返回一个切片切片，其中包含 b 中正则表达式最左侧匹配的文本及其子表达式的匹配项（如果有），如包注释中的“子匹配”说明所定义。返回值为 nil 表示不匹配

```golang
package main

import (
 "fmt"
 "regexp"
)

func main() {
 re := regexp.MustCompile(`foo(.?)`)
 fmt.Printf("%q\n", re.FindSubmatch([]byte(`seafood fool`)))
}
```

#### 11. func (re *Regexp) Longest() // 最长使将来的搜索更喜欢最左边最长的匹配项。也就是说，当与文本匹配时，正则表达式返回一个在输入（最左边）中尽可能早开始的匹配项，并在其中选择尽可能长的匹配项。此方法修改正则表达式，不能与任何其他方法同时调用

```golang
package main

import (
 "fmt"
 "regexp"
)

func main() {
 re := regexp.MustCompile(`a(|b)`)
 fmt.Println(re.FindString("ab")) // a
 re.Longest()
 fmt.Println(re.FindString("ab")) // ab
}
```

#### 12. func (re *Regexp) Match(b []byte) bool // Match 报告字节切片 b 是否包含正则表达式 re 的任何匹配项

```golang
package main

import (
 "fmt"
 "regexp"
)

func main() {
 re := regexp.MustCompile(`foo.?`)
 fmt.Println(re.Match([]byte(`seafood fool`))) // true
 fmt.Println(re.Match([]byte(`something else`))) // false
}
```

#### 13. func (re *Regexp) ReplaceAll(src, repl []byte) []byte // ReplaceAll 返回 src 的副本，将正则表达式的匹配项替换为替换文本 repl。在 repl 内部，$ 符号被解释为 Expand 中，因此例如 $1 表示第一个子匹配的文本

```golang
package main

import (
 "fmt"
 "regexp"
)

func main() {
 re := regexp.MustCompile(`a(x*)b`)
 fmt.Printf("%s\n", re.ReplaceAll([]byte("-ab-axxb-"), []byte("T"))) // -T-T-
 fmt.Printf("%s\n", re.ReplaceAll([]byte("-ab-axxb-"), []byte("$1"))) // --xx-
 fmt.Printf("%s\n", re.ReplaceAll([]byte("-ab-axxb-"), []byte("$1W"))) // ---
 fmt.Printf("%s\n", re.ReplaceAll([]byte("-ab-axxb-"), []byte("${1}W"))) // -W-xxW-
}
```

#### 14. func (re *Regexp) Split(s string, n int) []string // 将切片 s 拆分为由表达式分隔的子字符串，并在这些表达式匹配项之间返回子字符串的切片

此方法返回的切片由 FindAllString 返回的切片中未包含的所有 s 子字符串组成。在不包含元字符的表达式上调用时，它等效于字符串。

```golang
package main

import (
 "fmt"
 "regexp"
)

func main() {
 a := regexp.MustCompile(`a`) 
 fmt.Println(a.Split("banana", -1)) // [b n n ]
 fmt.Println(a.Split("banana", 0)) // []
 fmt.Println(a.Split("banana", 1)) // [banana]
 fmt.Println(a.Split("banana", 2)) // [b nana]
 zp := regexp.MustCompile(`z+`) 
 fmt.Println(zp.Split("pizza", -1))  // [pi a]
 fmt.Println(zp.Split("pizza", 0)) // []
 fmt.Println(zp.Split("pizza", 1)) // [pizza]
 fmt.Println(zp.Split("pizza", 2)) // [pi a]
}
```

[regexp usage](https://pkg.go.dev/regexp)

# golang regexp 库

#### 1. func Match(pattern string, b []byte) (matched bool, err error) // Match 报告字节切片 b 是否包含正则表达式模式的任何匹配项。更复杂的查询需要使用编译和完整的正则表达式接口

```golang
package main

import (
 "fmt"
 "regexp"
)

func main() {
 matched, err := regexp.Match(`foo.*`, []byte(`seafood`))
 fmt.Println(matched, err)
 matched, err = regexp.Match(`bar.*`, []byte(`seafood`))
 fmt.Println(matched, err)
 matched, err = regexp.Match(`a(b`, []byte(`seafood`))
 fmt.Println(matched, err)

}
```

#### 2. func MatchReader(pattern string, r io.RuneReader) (matched bool, err error) // MatchReader 报告 RuneReader 返回的文本是否包含与正则表达式模式的任何匹配项。更复杂的查询需要使用编译和完整的正则表达式接口

#### 3. func MatchString(pattern string, s string) (matched bool, err error) // MatchString 报告字符串 s 是否包含正则表达式模式的任何匹配项。更复杂的查询需要使用编译和完整的正则表达式接口

#### 4. func QuoteMeta(s string) string // QuoteMeta 返回一个字符串，该字符串转义参数文本内的所有正则表达式元字符;返回的字符串是与文本文本匹配的正则表达式

```golang
package main

import (
 "fmt"
 "regexp"
)

func main() {
 fmt.Println(regexp.QuoteMeta(`Escaping symbols like: .+*?()|[]{}^$`))
}
// Escaping symbols like: \.\+\*\?\(\)\|\[\]\{\}\^\$
```

#### 5. func Compile(expr string) (*Regexp, error) // 编译将分析正则表达式，如果成功，则返回可用于与文本匹配的正则表达式对象

#### 6. func MustCompile(str string) *Regexp // MustCompile 类似于编译，但如果表达式无法解析，则会崩溃。它简化了保存已编译正则表达式的全局变量的安全初始化

#### 7. func (re *Regexp) Find(b []byte) []byte // Find 返回一个切片，其中包含正则表达式 b 中最左边匹配项的文本。返回值为 nil 表示不匹配

```golang
package main

import (
 "fmt"
 "regexp"
)

func main() {
 re := regexp.MustCompile(`foo.?`)
 fmt.Printf("%q\n", re.Find([]byte(`seafood fool`))) // food
}
```

#### 8. func (re *Regexp) FindAll(b []byte, n int) [][]byte // FindAll是Find的“All”版本;它返回表达式的所有连续匹配项的切片，如包注释中的“All”描述所定义。返回值为 nil 表示不匹配

```golang
package main

import (
 "fmt"
 "regexp"
)

func main() {
 re := regexp.MustCompile(`foo.?`)
 fmt.Printf("%q\n", re.FindAll([]byte(`seafood fool`), -1)) // ["food" "fool"]
}
```

#### 9. func (re *Regexp) FindAllString(s string, n int) []string // FindAllString是FindString的“All”版本;它返回表达式的所有连续匹配项的切片，如包注释中的“All”描述所定义。返回值为 nil 表示不匹配

```golang
package main

import (
 "fmt"
 "regexp"
)

func main() {
 re := regexp.MustCompile(`a.`)
 fmt.Println(re.FindAllString("paranormal", -1))
 fmt.Println(re.FindAllString("paranormal", 2))
 fmt.Println(re.FindAllString("graal", -1))
 fmt.Println(re.FindAllString("none", -1))
}
```

#### 10. func (re *Regexp) FindSubmatch(b []byte) [][]byte // FindSubmatch 返回一个切片切片，其中包含 b 中正则表达式最左侧匹配的文本及其子表达式的匹配项（如果有），如包注释中的“子匹配”说明所定义。返回值为 nil 表示不匹配

```golang
package main

import (
 "fmt"
 "regexp"
)

func main() {
 re := regexp.MustCompile(`foo(.?)`)
 fmt.Printf("%q\n", re.FindSubmatch([]byte(`seafood fool`)))
}
```

#### 11. func (re *Regexp) Longest() // 最长使将来的搜索更喜欢最左边最长的匹配项。也就是说，当与文本匹配时，正则表达式返回一个在输入（最左边）中尽可能早开始的匹配项，并在其中选择尽可能长的匹配项。此方法修改正则表达式，不能与任何其他方法同时调用

```golang
package main

import (
 "fmt"
 "regexp"
)

func main() {
 re := regexp.MustCompile(`a(|b)`)
 fmt.Println(re.FindString("ab")) // a
 re.Longest()
 fmt.Println(re.FindString("ab")) // ab
}
```

#### 12. func (re *Regexp) Match(b []byte) bool // Match 报告字节切片 b 是否包含正则表达式 re 的任何匹配项

```golang
package main

import (
 "fmt"
 "regexp"
)

func main() {
 re := regexp.MustCompile(`foo.?`)
 fmt.Println(re.Match([]byte(`seafood fool`))) // true
 fmt.Println(re.Match([]byte(`something else`))) // false
}
```

#### 13. func (re *Regexp) ReplaceAll(src, repl []byte) []byte // ReplaceAll 返回 src 的副本，将正则表达式的匹配项替换为替换文本 repl。在 repl 内部，$ 符号被解释为 Expand 中，因此例如 $1 表示第一个子匹配的文本

```golang
package main

import (
 "fmt"
 "regexp"
)

func main() {
 re := regexp.MustCompile(`a(x*)b`)
 fmt.Printf("%s\n", re.ReplaceAll([]byte("-ab-axxb-"), []byte("T"))) // -T-T-
 fmt.Printf("%s\n", re.ReplaceAll([]byte("-ab-axxb-"), []byte("$1"))) // --xx-
 fmt.Printf("%s\n", re.ReplaceAll([]byte("-ab-axxb-"), []byte("$1W"))) // ---
 fmt.Printf("%s\n", re.ReplaceAll([]byte("-ab-axxb-"), []byte("${1}W"))) // -W-xxW-
}
```

#### 14. func (re *Regexp) Split(s string, n int) []string // 将切片 s 拆分为由表达式分隔的子字符串，并在这些表达式匹配项之间返回子字符串的切片

此方法返回的切片由 FindAllString 返回的切片中未包含的所有 s 子字符串组成。在不包含元字符的表达式上调用时，它等效于字符串。

```golang
package main

import (
 "fmt"
 "regexp"
)

func main() {
 a := regexp.MustCompile(`a`) 
 fmt.Println(a.Split("banana", -1)) // [b n n ]
 fmt.Println(a.Split("banana", 0)) // []
 fmt.Println(a.Split("banana", 1)) // [banana]
 fmt.Println(a.Split("banana", 2)) // [b nana]
 zp := regexp.MustCompile(`z+`) 
 fmt.Println(zp.Split("pizza", -1))  // [pi a]
 fmt.Println(zp.Split("pizza", 0)) // []
 fmt.Println(zp.Split("pizza", 1)) // [pizza]
 fmt.Println(zp.Split("pizza", 2)) // [pi a]
}
```

[regexp usage](https://pkg.go.dev/regexp)

# golang 内置库 strconv

**strconv 实现与基本数据类型的字符串表示形式之间的转换。**

### 1. 数值转换

最常见的数字转换是 Atoi（字符串到 int）和 Itoa（int 到字符串）。

```golang
i, err := strconv.Atoi("-42")
s := strconv.Itoa(-42)
```

这些假定为十进制和 Go int 类型。

ParseBool、ParseFloat、ParseInt 和 ParseUint 将字符串转换为值：

```golang
b, err := strconv.ParseBool("true")
f, err := strconv.ParseFloat("3.1415", 64)
i, err := strconv.ParseInt("-42", 10, 64)
u, err := strconv.ParseUint("42", 10, 64)
```

解析函数返回最宽的类型（float64、int64 和 uint64），但如果 size 参数指定较窄的宽度，则结果可以转换为较窄的类型而不会丢失数据：

```golang
s := "2147483647" // biggest int32
i64, err := strconv.ParseInt(s, 10, 32)
...
i := int32(i64)
```

FormatBool、FormatFloat、FormatInt 和 FormatUint 将值转换为字符串：

```golang
s := strconv.FormatBool(true)
s := strconv.FormatFloat(3.1415, 'E', -1, 64)
s := strconv.FormatInt(-42, 16)
s := strconv.FormatUint(42, 16)
```

AppendBool、AppendFloat、AppendInt 和 AppendUint 类似，但将格式化的值追加到目标切片。

### 2. 字符串转换¶

Quote 和 QuoteToASCII 将字符串转换为带引号的 Go 字符串文本。后者通过转义任何非 ASCII Unicode 来保证结果是 ASCII 字符串，其值为 \u：

```golang
q := strconv.Quote("Hello, 世界")
q := strconv.QuoteToASCII("Hello, 世界")
```

QuoteRune 和 QuoteRuneToASCII 是相似的，但接受符文并返回引用的 Go 符文文字。

取消引用和取消引用字符取消引用 Go 字符串和符文文本。

#### Func Atoi

func Atoi(s string) (int, error)
Atoi 等效于 ParseInt（s， 10， 0），转换为 int 类型。

```golang
package main

import (
    "fmt"
    "strconv"
)

func main() {
    v := "10"
    if s, err := strconv.Atoi(v); err == nil {
        fmt.Printf("%T, %v", s, s)
    }
}
```

......  
[回到顶部](#golang)  
......  

# golang 内置库 strings

## 常用函数

### 1. func Clone(s string) string // 克隆返回 的全新副本。它保证将 s 的副本复制到新的分配中，这在仅保留大得多的字符串的一个小子字符串时可能很重要。使用克隆可以帮助此类程序使用更少的内存。当然，由于使用克隆会复制副本，因此过度使用克隆会使程序使用更多内存。克隆通常只应很少使用，并且仅当分析表明需要时才使用。对于长度为零的字符串，将返回字符串 “”，并且不进行任何分配

### 2. func Compare(a, b string) int // Compare 返回一个整数，该整数按字典顺序比较两个字符串。如果 a == b，则结果为 0;如果 a < b，则结果为 -1;如果> b，则结果为 +1

包含比较仅用于与包字节的对称性。使用内置的字符串比较运算符 ==、<、>等通常更清晰且始终更快。

```golang
package main

import (
 "fmt"
 "strings"
)

func main() {
 fmt.Println(strings.Compare("a", "b"))
 fmt.Println(strings.Compare("a", "a"))
 fmt.Println(strings.Compare("b", "a"))
}
```

### 3. func Contains(s, substr string) bool // 包含子字符串是否在 s 内的报告

```golang
package main

import (
 "fmt"
 "strings"
)

func main() {
 fmt.Println(strings.Contains("seafood", "foo"))  // true
 fmt.Println(strings.Contains("seafood", "bar"))  // false
 fmt.Println(strings.Contains("seafood", ""))  // true
 fmt.Println(strings.Contains("", ""))  //true
}
```

### 4. func Count(s, substr string) int // Count 计算以 s 为单位的 substr 的非重叠实例数。如果 substr 是空字符串，则 Count 返回 1 + 以 s 为单位的 Unicode 码位数

```golang
package main

import (
 "fmt"
 "strings"
)

func main() {
 fmt.Println(strings.Count("cheese", "e"))  // 3
 fmt.Println(strings.Count("five", "")) // before & after each rune  // 5
}
```

### 5. func Index(s, substr string) int // 返回 s 中 substr 的第一个实例的索引，如果 s 中不存在 substr，则返回 -1

```golang
package main

import (
 "fmt"
 "strings"
)

func main() {
 fmt.Println(strings.Index("chicken", "ken"))  // 4
 fmt.Println(strings.Index("chicken", "dmr"))  / -1
}
```

### 6. func Join(elems []string, sep string) string  // Join 连接其第一个参数的元素以创建单个字符串。分隔符字符串 sep 放置在结果字符串中的元素之间

```golang
package main

import (
 "fmt"
 "strings"
)

func main() {
 s := []string{"foo", "bar", "baz"}
 fmt.Println(strings.Join(s, ", ")) // foo, bar, baz
}
```

### 7. func LastIndex(s, substr string) int // LastIndex 返回 s 中 substr 的最后一个实例的索引，如果 s 中不存在 substr，则返回 -1

```golang
package main

import (
 "fmt"
 "strings"
)

func main() {
 fmt.Println(strings.Index("go gopher", "go"))  // 0
 fmt.Println(strings.LastIndex("go gopher", "go")) // 3
 fmt.Println(strings.LastIndex("go gopher", "rodent")) // -1
}
```

### 8. func Map(mapping func(rune) rune, s string) string // Map 返回字符串 s 的副本，其中所有字符都根据映射函数进行了修改。如果映射返回负值，则从字符串中删除该字符，不进行替换

```golang
package main

import (
 "fmt"
 "strings"
)

func main() {
 rot13 := func(r rune) rune {
  switch {
  case r >= 'A' && r <= 'Z':
   return 'A' + (r-'A'+13)%26
  case r >= 'a' && r <= 'z':
   return 'a' + (r-'a'+13)%26
  }
  return r
 }
 fmt.Println(strings.Map(rot13, "'Twas brillig and the slithy gopher..."))
}
// 'Gjnf oevyyvt naq gur fyvgul tbcure...
```

### 9. func Replace(s, old, new string, n int) string //Replace 返回字符串 s 的副本，其中包含由 new 替换的旧实例的前 n 个非重叠实例。如果 old 为空，它将在字符串的开头和每个 UTF-8 序列之后匹配，从而为 k-rune 字符串产生最多 k+1 个替换。如果 n < 0，则对替换次数没有限制

```golang
package main

import (
 "fmt"
 "strings"
)

func main() {
 fmt.Println(strings.Replace("oink oink oink", "k", "ky", 2)) // oinky oinky oink
 fmt.Println(strings.Replace("oink oink oink", "oink", "moo", -1)) // moo moo moo
}
```

### 10. func Split(s, sep string) []string // 将切片 s 拆分为由 sep 分隔的所有子字符串，并在这些分隔符之间返回子字符串的切片  

如果 s 不包含 sep 并且 sep 不为空，则 Split 返回长度为 1 的切片，其唯一元素为 s。  
如果 sep 为空，则拆分在每个 UTF-8 序列之后拆分。如果 s 和 sep 都为空，则 Split 返回一个空切片。  
它等效于计数为 -1 的 SplitN。  

```golang
package main

import (
 "fmt"
 "strings"
)

func main() {
 fmt.Printf("%q\n", strings.Split("a,b,c", ",")) // ["a" "b" "c"]
 fmt.Printf("%q\n", strings.Split("a man a plan a canal panama", "a ")) // ["" "man " "plan " "canal panama"]
 fmt.Printf("%q\n", strings.Split(" xyz ", "")) // [" " "x" "y" "z" " "]
 fmt.Printf("%q\n", strings.Split("", "Bernardo O'Higgins")) // [""]
}
```

### 11. func ToLower(s string) string // ToLower 返回 s，其中所有 Unicode 字母都映射到其小写字母

```golang
package main

import (
 "fmt"
 "strings"
)

func main() {
 fmt.Println(strings.ToLower("Gopher")) // gopher
}
```

### 12. func ToUpper(s string) string // ToUpper 返回 s，其中所有 Unicode 字母都映射到其大写字母

```golang
package main

import (
 "fmt"
 "strings"
)

func main() {
 fmt.Println(strings.ToUpper("Gopher")) // GOPHER
}
```

### 13. func Trim(s, cutset string) string // Trim 返回字符串 s 的一个切片，其中删除了 cutset 中包含的所有前导和尾随 Unicode 代码点

```golang
package main

import (
 "fmt"
 "strings"
)

func main() {
 fmt.Print(strings.Trim("¡¡¡Hello, Gophers!!!", "!¡")) // Hello, Gophers
}
```

### 14. func TrimFunc(s string, f func(rune) bool) string // TrimFunc 返回字符串 s 的一部分，其中删除了满足 f（c） 的所有前导和尾随 Unicode 码位 c

```golang
package main

import (
 "fmt"
 "strings"
 "unicode"
)

func main() {
 fmt.Print(strings.TrimFunc("¡¡¡Hello, Gophers!!!", func(r rune) bool {
  return !unicode.IsLetter(r) && !unicode.IsNumber(r)
 }))
}
// Hello, Gophers
```

### 15. func TrimPrefix(s, prefix string) string // TrimPrefix 返回不带前导前缀字符串的 s。如果 s 不以前缀开头，则返回 s 不变

```golang
package main

import (
 "fmt"
 "strings"
)

func main() {
 var s = "¡¡¡Hello, Gophers!!!"
 s = strings.TrimPrefix(s, "¡¡¡Hello, ")
 s = strings.TrimPrefix(s, "¡¡¡Howdy, ") 
 fmt.Print(s) // Gophers!!!
}
```

### 16. func TrimSuffix(s, suffix string) string // TrimSendix 返回 s 而不提供尾随后缀字符串。如果 s 不以后缀结尾，则返回 s 不变

```golang
package main

import (
 "fmt"
 "strings"
)

func main() {
 var s = "¡¡¡Hello, Gophers!!!"
 s = strings.TrimSuffix(s, ", Gophers!!!")
 s = strings.TrimSuffix(s, ", Marmots!!!")
 fmt.Print(s) // ¡¡¡Hello
}
```

[strings usage](https://pkg.go.dev/strings)

......  
[回到顶部](#golang)  
......  

# golang 内置库 testing

**golang 标准库 testing 包为 Go 代码支持了自动化测试。使用 go test 命令来执行。**

## 介绍

### 函数测试定义

`func TestXxx(*testing.T)`

##### 这个 TestXxx 函数式放在一个文件尾部名 _test.go 中

一个简单的测试：

```golang
func TestAbs(t *testing.T) {
    got := Abs(-1)
    if got != 1 {
        t.Errorf("Abs(-1) = %d; want 1", got)
    }
}
```

## Benchmarks

函数定义：

`func BenchmarkXxx(*testing.B)`
测试基准通过 go test -bench 来执行。

+ -cover 命令行参数，显示覆盖率信息 一个简单的基准测试：

```golang
func BenchmarkHello(b *testing.B) {
    for i := 0; i < b.N; i++ {
        fmt.Sprintf("hello")
    }
}

BenchmarkHello    10000000    282 ns/op
```

基准函数通过执行 b.N 次。例如上面 10000000 次每个执行时间在 282 ns。

### Subtests and Sub-benchmarks(子测试与子基准)

这种子测试可以实现表驱动基准测试和创建分层测试。也可以提供通用的 setup 和 teardown 方法。

```golang
func TestFoo(t *testing.T) {
    // <setup code>
    t.Run("A=1", func(t *testing.T) { ... })
    t.Run("A=2", func(t *testing.T) { ... })
    t.Run("B=1", func(t *testing.T) { ... })
    // <tear-down code>
}
```

## Main

有时测试必须为测试代码添加额外的 setup 和 teardown 在测试之前和之后。也有时必须控制那些代码在主线程执行，去支持其他情况。代码定义：

`func TestMain(m *testing.M)`
当执行测试时会调用 TestMain，而不是直接运行测试。这时可以在 m.Run 的前后调用 setup 和 teardown 方法。

```golang
func TestMain(m *testing.M) {
    // call flag.Parse() here if TestMain uses flags
    // setup
    code := m.Run()
    // teardown
    os.Exit(code)
}
```

## 常用的测试方法

Error(args ...interface{}) 输出测试错误信息。
Log(args ...interface{}) 输出测试日志信息。
Parallel() 并发测试。
Fatal(args ...interface{}) 致命错误信息。
Skip(args ...interface{}) 跳过这个测试错误。  

## testdata  

testdata 测试文件夹下可以存放一些测试需要用到的测试数据、静态文件。

## 表驱动测试（Table-driven test）

表测试是通过构建数据表来运行测试的一种方法。可以结合 subtest 来覆盖各种测试情况。

```golang
func TestOrderSrv_OrderSendToPay(t *testing.T) {
    room := Room{}
    db.First(&room)
    order := test_createOrder(t, room)

    type args struct {
        order *models.Order
    }
    tests := []struct {
        name    string
        args    args
        wantErr bool
    }{
        {
            name: "提交订单",
            args: args{
                order: order,
            },
            wantErr: false,
        },
    }
    for _, tt := range tests {
        t.Run(tt.name, func(t *testing.T) {
            s := &OrderSrv{}
            if err := s.OrderSendToPay(tt.args.order); (err != nil) != tt.wantErr {
                t.Errorf("OrderSrv.OrderSendToPay() error = %v, wantErr %v", err, tt.wantErr)
            }
        })
    }
}
```

建议使用 vscode 或 golandIDE 的 Go 插件支持生成测试用例模板。

[testing usage](https://pkg.go.dev/testing)

......  
[回到顶部](#golang)  
......  

# golang 内置库 time

## time 常用函数

#### 1. func After(d Duration) <-chan Time  // 等待持续时间过去后，然后在返回的通道上发送当前时间。它相当于NewTimer（d）.C。在计时器触发之前，垃圾回收器不会恢复基础计时器。如果效率是一个问题，请改用 NewTimer，如果不再需要计时器，请调用 Timer。停止

```golang
package main

import (
 "fmt"
 "time"
)

var c chan int

func handle(int) {}

func main() {
 select {
 case m := <-c:
  handle(m)
 case <-time.After(10 * time.Second):
  fmt.Println("timed out")
 }
}
```

#### 2. func Sleep(d Duration) // 睡眠将暂停当前 goroutine 至少持续时间 d。负持续时间或零持续时间会导致睡眠立即恢复

```golang
package main

import (
 "time"
)

func main() {
 time.Sleep(100 * time.Millisecond)
}
```

#### 3. func Date(year int, month Month, day, hour, min, sec, nsec int, loc *Location) Time //Date 返回对应于  yyyy-mm-dd hh:mm:ss + nsec nanoseconds  在给定位置的相应时间区域中

```golang
package main

import (
 "fmt"
 "time"
)

func main() {
 t := time.Date(2009, time.November, 10, 23, 0, 0, 0, time.UTC)
 fmt.Printf("Go launched at %s\n", t.Local()) // Go launched at 2009-11-10 15:00:00 -0800 PST
}
```

#### 4. func Now() Time // Now 返回当前本地时间

```golang
package main

import (
    "fmt"
    "time"
)

func main(){
    fmt.println(time.Now())
}
```

[time usage](https://pkg.go.dev/time)

......  
[回到顶部](#golang)  
......  
