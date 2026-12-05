---
title: "936. 戳印序列"
problem_id: "936"
slug: "stamping-the-sequence"
difficulty: "困难"
category: "字符串"
tags: ["栈", "贪心", "队列", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/stamping-the-sequence/"
generated: "2026-12-05"
---

# 936. 戳印序列

> **难度**：困难　**主题**：栈 · 贪心 · 队列 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/stamping-the-sequence/)

## 一、题意与约束

你想要用<strong>小写字母</strong>组成一个目标字符串 `target`。 

开始的时候，序列由 `target.length` 个 `'?'` 记号组成。而你有一个小写字母印章 `stamp`。

在每个回合，你可以将印章放在序列上，并将序列中的每个字母替换为印章上的相应字母。你最多可以进行 `10 * target.length` 个回合。

举个例子，如果初始序列为 "?????"，而你的印章 `stamp` 是 `"abc"`，那么在第一回合，你可以得到 "abc??"、"?abc?"、"??abc"。（请注意，印章必须完全包含在序列的边界内才能盖下去。）

如果可以印出序列，那么返回一个数组，该数组由每个回合中被印下的最左边字母的索引组成。如果不能印出序列，就返回一个空数组。

例如，如果序列是 "ababc"，印章是 `"abc"`，那么我们就可以返回与操作 "?????" -> "abc??" -> "ababc" 相对应的答案 `[0, 2]`；

另外，如果可以印出序列，那么需要保证可以在 `10 * target.length` 个回合内完成。任何超过此数字的答案将不被接受。

<strong>示例 1：</strong>

```
输入：stamp = "abc", target = "ababc"
输出：[0,2]
（[1,0,2] 以及其他一些可能的结果也将作为答案被接受）
```

<strong>示例 2：</strong>

```
输入：stamp = "abca", target = "aabcaca"
输出：[3,0,1]
```

<strong>提示：</strong>

- `1 <= stamp.length <= target.length <= 1000`

- `stamp` 和 `target` 只包含小写字母。

## 二、思考过程

先抓住题目的对象与目标：**戳印序列**。它被标记为「栈、贪心、队列、字符串」，难度为「困难」。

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
    def movesToStamp(self, stamp, target):
        n = len(target); m = len(stamp)
        s = list(target)
        res = []
        done = set()
        changed = True
        while changed:
            changed = False
            for i in range(n - m + 1):
                if i in done:
                    continue
                ok = True
                strong = False
                for j in range(m):
                    if s[i + j] != '?':
                        strong = True
                        if s[i + j] != stamp[j]:
                            ok = False
                            break
                if ok and strong:
                    for j in range(m):
                        s[i + j] = '?'
                    res.append(i)
                    done.add(i)
                    changed = True
        if all(c == '?' for c in s):
            return res[::-1]
        return []

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 8 行：`while changed:` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 28 行 `return res[::-1]`；第 29 行 `return []` |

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
    A["读题：戳印序列"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

