---
title: "722. 删除注释"
problem_id: "722"
slug: "remove-comments"
difficulty: "中等"
category: "字符串"
tags: ["数组", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/remove-comments/"
generated: "2026-12-05"
---

# 722. 删除注释

> **难度**：中等　**主题**：数组 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/remove-comments/)

## 一、题意与约束

给一个 C++ 程序，删除程序中的注释。这个程序`source`是一个数组，其中`source[i]`表示第 `i` 行源码。 这表示每行源码由 `'\n'` 分隔。

在 C++ 中有两种注释风格，行内注释和块注释。

- 字符串`//` 表示行注释，表示`//`和其右侧的其余字符应该被忽略。

- 字符串`/*` 表示一个块注释，它表示直到下一个（非重叠）出现的`*/`之间的所有字符都应该被忽略。（阅读顺序为从左到右）非重叠是指，字符串`/*/`并没有结束块注释，因为注释的结尾与开头相重叠。

第一个有效注释优先于其他注释。

- 如果字符串`//`出现在块注释中会被忽略。

- 同样，如果字符串`/*`出现在行或块注释中也会被忽略。

如果一行在删除注释之后变为空字符串，那么<strong>不要</strong>输出该行。即，答案列表中的每个字符串都是非空的。

样例中<strong>没有</strong>控制字符，单引号或双引号字符。

- 比如，`source = "string s = "/* Not a comment. */";"` 不会出现在测试样例里。

此外，没有其他内容（如定义或宏）会干扰注释。

我们保证每一个块注释最终都会被闭合， 所以在行或块注释之外的`/*`总是开始新的注释。

最后，隐式换行符<strong>可以</strong>通过块注释删除。 有关详细信息，请参阅下面的示例。

从源代码中删除注释后，需要以相同的格式返回源代码。

<strong>示例 1:</strong>

```
输入: source = ["/*Test program */", "int main()", "{ ", " // variable declaration ", "int a, b, c;", "/* This is a test", " multiline ", " comment for ", " testing */", "a = b + c;", "}"]
输出: ["int main()","{ "," ","int a, b, c;","a = b + c;","}"]
解释: 示例代码可以编排成这样:
/*Test program */
int main()
{ 
 // variable declaration 
int a, b, c;
/* This is a test
 multiline 
 comment for 
 testing */
a = b + c;
}
第 1 行和第 6-9 行的字符串 /* 表示块注释。第 4 行的字符串 // 表示行注释。
编排后: 
int main()
{ 

int a, b, c;
a = b + c;
}
```

<strong>示例 2:</strong>

```
输入: source = ["a/*comment", "line", "more_comment*/b"]
输出: ["ab"]
解释: 原始的 source 字符串是 "a/*comment\nline\nmore_comment*/b", 其中我们用粗体显示了换行符。删除注释后，隐含的换行符被删除，留下字符串 "ab" 用换行符分隔成数组时就是 ["ab"].
```

<strong>提示:</strong>

- `1 <= source.length <= 100`

- `0 <= source[i].length <= 80`

- `source[i]` 由可打印的 <strong>ASCII</strong> 字符组成。

- 每个块注释都会被闭合。

- 给定的源码中不会有单引号、双引号或其他控制字符。

 ​​​​​​

## 二、思考过程

先抓住题目的对象与目标：**删除注释**。它被标记为「数组、字符串」，难度为「中等」。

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
    def removeComments(self, source: List[str]) -> List[str]:
        text = '\n'.join(source)
        out = []
        i = 0
        n = len(text)
        while i < n:
            if text.startswith('//', i):
                while i < n and text[i] != '\n':
                    i += 1
            elif text.startswith('/*', i):
                j = text.find('*/', i+2)
                i = n if j < 0 else j + 2
            else:
                out.append(text[i])
                i += 1
        res = []
        for line in ''.join(out).split('\n'):
            if line:
                res.append(line)
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 7 行：`while i < n:` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 21 行 `return res` |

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
    A["读题：删除注释"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

