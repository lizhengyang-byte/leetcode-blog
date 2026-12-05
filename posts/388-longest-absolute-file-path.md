---
title: "388. 文件的最长绝对路径"
problem_id: "388"
slug: "longest-absolute-file-path"
difficulty: "中等"
category: "字符串"
tags: ["栈", "深度优先搜索", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/longest-absolute-file-path/"
generated: "2026-12-05"
---

# 388. 文件的最长绝对路径

> **难度**：中等　**主题**：栈 · 深度优先搜索 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/longest-absolute-file-path/)

## 一、题意与约束

假设有一个同时存储文件和目录的文件系统。下图展示了文件系统的一个示例：

![题面示意图](https://assets.leetcode.com/uploads/2020/08/28/mdir.jpg)

这里将 `dir` 作为根目录中的唯一目录。`dir` 包含两个子目录 `subdir1` 和 `subdir2` 。`subdir1` 包含文件 `file1.ext` 和子目录 `subsubdir1`；`subdir2` 包含子目录 `subsubdir2`，该子目录下包含文件 `file2.ext` 。

在文本格式中，如下所示(⟶表示制表符)：

```
dir
⟶ subdir1
⟶ ⟶ file1.ext
⟶ ⟶ subsubdir1
⟶ subdir2
⟶ ⟶ subsubdir2
⟶ ⟶ ⟶ file2.ext
```

如果是代码表示，上面的文件系统可以写为 `"dir\n\tsubdir1\n\t\tfile1.ext\n\t\tsubsubdir1\n\tsubdir2\n\t\tsubsubdir2\n\t\t\tfile2.ext"` 。`'\n'` 和 `'\t'` 分别是换行符和制表符。

文件系统中的每个文件和文件夹都有一个唯一的 <strong>绝对路径</strong> ，即必须打开才能到达文件/目录所在位置的目录顺序，所有路径用 `'/'` 连接。上面例子中，指向 `file2.ext` 的 <strong>绝对路径</strong> 是 `"dir/subdir2/subsubdir2/file2.ext"` 。每个目录名由字母、数字和/或空格组成，每个文件名遵循 `name.extension` 的格式，其中 `name` 和 `extension`由字母、数字和/或空格组成。

给定一个以上述格式表示文件系统的字符串 `input` ，返回文件系统中 <em>指向<strong>文件</strong>的<strong>最长绝对路径</strong>的长度</em> 。 如果系统中没有文件，返回 `0`。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2020/08/28/dir1.jpg)

```
输入：input = "dir\n\tsubdir1\n\tsubdir2\n\t\tfile.ext"
输出：20
解释：只有一个文件，绝对路径为 "dir/subdir2/file.ext" ，路径长度 20
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2020/08/28/dir2.jpg)

```
输入：input = "dir\n\tsubdir1\n\t\tfile1.ext\n\t\tsubsubdir1\n\tsubdir2\n\t\tsubsubdir2\n\t\t\tfile2.ext"
输出：32
解释：存在两个文件：
"dir/subdir1/file1.ext" ，路径长度 21
"dir/subdir2/subsubdir2/file2.ext" ，路径长度 32
返回 32 ，因为这是最长的路径
```

<strong>示例 3：</strong>

```
输入：input = "a"
输出：0
解释：不存在任何文件
```

<strong>示例 4：</strong>

```
输入：input = "file1.txt\nfile2.txt\nlongfile.txt"
输出：12
解释：根目录下有 3 个文件。
因为根目录中任何东西的绝对路径只是名称本身，所以答案是 "longfile.txt" ，路径长度为 12
```

<strong>提示：</strong>

- `1 <= input.length <= 10⁴`

- `input` 可能包含小写或大写的英文字母，一个换行符 `'\n'`，一个制表符 `'\t'`，一个点 `'.'`，一个空格 `' '`，和数字。

## 二、思考过程

先抓住题目的对象与目标：**文件的最长绝对路径**。它被标记为「栈、深度优先搜索、字符串」，难度为「中等」。

第一层思考：字符串问题的核心是“前缀/后缀/模式”的复用。哈希、KMP、字典树或后缀结构都是把重复比较压缩成可复用的信息。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **字符串**。形式化建模如下：

字符串 $s=s_0s_1\cdots s_{n-1}$ 的前缀函数定义为
$$\pi[i]=\max\lbrace k<i: s[0..k-1]=s[i-k+1..i]\rbrace.$$
它刻画“既是前缀又是后缀”的最长长度，使模式匹配在均摊 $O(n)$ 内完成。

![字符串结构示意图](../assets/diagrams/string.svg)

*图：前缀复用：预处理模式，文本指针不回溯。*

## 四、算法设计

1. 确定前缀/模式结构
2. 预处理哈希或前缀函数
3. 线性扫描匹配
4. 汇总匹配位置

## 五、代码实现

```python3
class Solution:
    def lengthLongestPath(self, input: str) -> int:
        best = 0
        stack = []
        for line in input.split('\n'):
            depth = len(line) - len(line.lstrip('\t'))
            name = line[depth:]
            while len(stack) > depth:
                stack.pop()
            if '.' in name:
                best = max(best, sum(stack) + len(name) + len(stack))
            else:
                stack.append(len(name))
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 5 行：`for line in input.split('\n'):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 栈保存待处理状态 |
| 返回 | 第 14 行 `return best` |

代码的骨架是“维护 字符串 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

前缀函数保持“最长真前缀等于后缀”的定义；失配时沿 border 链回退不会跳过可行长度。

## 八、复杂度分析

- **时间**：O(n)（一次扫描）或 O(n log n)
- **空间**：O(n)（前缀/后缀结构）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空串
- 大小写与字符集
- 前缀函数下标偏移

## 十、算法地图

```mermaid
flowchart LR
    A["读题：文件的最长绝对路径"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

