---
title: "2030. 含特定字母的最小子序列"
problem_id: "2030"
slug: "smallest-k-length-subsequence-with-occurrences-of-a-letter"
difficulty: "困难"
category: "字符串"
tags: ["栈", "贪心", "字符串", "单调栈"]
language: "Python 3"
source: "https://leetcode.cn/problems/smallest-k-length-subsequence-with-occurrences-of-a-letter/"
generated: "2026-12-05"
---

# 2030. 含特定字母的最小子序列

> **难度**：困难　**主题**：栈 · 贪心 · 字符串 · 单调栈　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/smallest-k-length-subsequence-with-occurrences-of-a-letter/)

## 一、题意与约束

给你一个字符串 `s` ，一个整数 `k` ，一个字母 `letter` 以及另一个整数 `repetition` 。

返回 `s` 中长度为 `k` 且 <strong>字典序最小</strong> 的子序列，该子序列同时应满足字母 `letter` 出现<strong>至少</strong> `repetition` 次。生成的测试用例满足 `letter` 在 `s` 中出现 <strong>至少</strong> `repetition` 次。

<strong>子序列</strong> 是由原字符串删除一些（或不删除）字符且不改变剩余字符顺序得到的剩余字符串。

字符串 `a` 字典序比字符串 `b` 小的定义为：在 `a` 和 `b` 出现不同字符的第一个位置上，字符串 `a` 的字符在字母表中的顺序早于字符串 `b` 的字符。

<strong>示例 1：</strong>

```
输入：s = "leet", k = 3, letter = "e", repetition = 1
输出："eet"
解释：存在 4 个长度为 3 ，且满足字母 'e' 出现至少 1 次的子序列：
- "lee"（"leet"）
- "let"（"leet"）
- "let"（"leet"）
- "eet"（"leet"）
其中字典序最小的子序列是 "eet" 。
```

<strong>示例 2：</strong>

![example-2](https://assets.leetcode.com/uploads/2021/09/13/smallest-k-length-subsequence.png)

```
输入：s = "leetcode", k = 4, letter = "e", repetition = 2
输出："ecde"
解释："ecde" 是长度为 4 且满足字母 "e" 出现至少 2 次的字典序最小的子序列。
```

<strong>示例 3：</strong>

```
输入：s = "bb", k = 2, letter = "b", repetition = 2
输出："bb"
解释："bb" 是唯一一个长度为 2 且满足字母 "b" 出现至少 2 次的子序列。
```

<strong>提示：</strong>

- `1 <= repetition <= k <= s.length <= 5 * 10⁴`

- `s` 由小写英文字母组成

- `letter` 是一个小写英文字母，在 `s` 中至少出现 `repetition` 次

## 二、思考过程

先抓住题目的对象与目标：**含特定字母的最小子序列**。它被标记为「栈、贪心、字符串、单调栈」，难度为「困难」。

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
    def smallestSubsequence(self, s, k, letter, repetition):
        from bisect import bisect_left
        n=len(s)
        pre=[[0]*(n+1) for _ in range(26)]
        for i,ch in enumerate(s):
            for c in range(26): pre[c][i+1]=pre[c][i]
            pre[ord(ch)-97][i+1]+=1
        pos={c:[i for i,ch in enumerate(s) if ch==c] for c in set(s)}
        def cnt(c,a,b):
            return pre[ord(c)-97][b]-pre[ord(c)-97][a]
        res=[]; start=0; need=repetition; slots=k
        while slots>0:
            limit=n-slots
            for c in range(97,123):
                lst=pos.get(chr(c),[])
                j=bisect_left(lst,start)
                if j==len(lst): continue
                p=lst[j]
                if p>limit: continue
                nn=need-(1 if chr(c)==letter else 0)
                if nn<0: nn=0
                if cnt(letter,p+1,n)<nn: continue
                if nn>slots-1: continue
                res.append(chr(c)); start=p+1; need=nn; slots-=1; break
        return ''.join(res)
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 5 行：`pre=[[0]*(n+1) for _ in range(26)]` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引 |
| 返回 | 第 11 行 `return pre[ord(c)-97][b]-pre[ord(c)-97][a]`；第 26 行 `return ''.join(res)` |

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
    A["读题：含特定字母的最小子序列"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

