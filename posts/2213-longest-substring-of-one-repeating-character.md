---
title: "2213. 由单个字符重复的最长子字符串"
problem_id: "2213"
slug: "longest-substring-of-one-repeating-character"
difficulty: "困难"
category: "树与递归"
tags: ["线段树", "数组", "字符串", "有序集合"]
language: "Python 3"
source: "https://leetcode.cn/problems/longest-substring-of-one-repeating-character/"
generated: "2026-12-04"
---

# 2213. 由单个字符重复的最长子字符串

> **难度**：困难　**主题**：线段树 · 数组 · 字符串 · 有序集合　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/longest-substring-of-one-repeating-character/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始的字符串 `s` 。另给你一个下标从 <strong>0</strong> 开始、长度为 `k` 的字符串 `queryCharacters` ，一个下标从 `0` 开始、长度也是 `k` 的整数 <strong>下标</strong> 数组 `queryIndices` ，这两个都用来描述 `k` 个查询。

第 `i` 个查询会将 `s` 中位于下标 `queryIndices[i]` 的字符更新为 `queryCharacters[i]` 。

返回一个长度为 `k` 的数组 `lengths` ，其中 `lengths[i]` 是在执行第 `i` 个查询 <strong>之后</strong> `s` 中仅由 <strong>单个字符重复</strong> 组成的 <strong>最长子字符串</strong> 的 <strong>长度</strong> <em>。</em>

<strong>示例 1：</strong>

```
输入：s = "babacc", queryCharacters = "bcb", queryIndices = [1,3,3]
输出：[3,3,4]
解释：
- 第 1 次查询更新后 s = "bbbacc" 。由单个字符重复组成的最长子字符串是 "bbb" ，长度为 3 。
- 第 2 次查询更新后 s = "bbbccc" 。由单个字符重复组成的最长子字符串是 "bbb" 或 "ccc"，长度为 3 。
- 第 3 次查询更新后 s = "bbbbcc" 。由单个字符重复组成的最长子字符串是 "bbbb" ，长度为 4 。
因此，返回 [3,3,4] 。
```

<strong>示例 2：</strong>

```
输入：s = "abyzz", queryCharacters = "aa", queryIndices = [2,1]
输出：[2,3]
解释：
- 第 1 次查询更新后 s = "abazz" 。由单个字符重复组成的最长子字符串是 "zz" ，长度为 2 。
- 第 2 次查询更新后 s = "aaazz" 。由单个字符重复组成的最长子字符串是 "aaa" ，长度为 3 。
因此，返回 [2,3] 。
```

<strong>提示：</strong>

- `1 <= s.length <= 10⁵`

- `s` 由小写英文字母组成

- `k == queryCharacters.length == queryIndices.length`

- `1 <= k <= 10⁵`

- `queryCharacters` 由小写英文字母组成

- `0 <= queryIndices[i] < s.length`

## 二、思考过程

先抓住题目的对象与目标：**由单个字符重复的最长子字符串**。它被标记为「线段树、数组、字符串、有序集合」，难度为「困难」。

第一层思考：树的结构天然递归：整棵树的答案由若干子树的答案组合而成。先定义子问题返回什么，再决定先序、后序或层序合并。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **树与递归**。形式化建模如下：

以 $u$ 为根的子树记为 $T(u)$。若子问题的解为 $F(u)$，常见合并式为
$$F(u)=\bigoplus_{v\in child(u)} F(v)\ \oplus\ val(u),$$
其中 $\oplus$ 依题意取和、最值或计数。递归深度等于树高 $h$，最坏 $h=n$。

![树与递归结构示意图](../assets/diagrams/tree.svg)

*图：子树分解：递归返回值合并为父节点答案。*

## 四、算法设计

1. 定义递归函数返回值
2. 处理空节点
3. 递归子树并合并
4. 返回当前子树答案

## 五、代码实现

```python3

class Solution:
    def longestRepeating(self, s: str, queryCharacters: str, queryIndices: list[int]) -> list[int]:
        n = len(s)
        N = 1
        while N < n:
            N <<= 1
        L = [0] * (2 * N)
        P = [0] * (2 * N)
        Sf = [0] * (2 * N)
        B = [0] * (2 * N)
        LC = [-1] * (2 * N)
        RC = [-1] * (2 * N)
        for i in range(n):
            p = N + i
            v = ord(s[i])
            L[p] = P[p] = Sf[p] = B[p] = 1
            LC[p] = RC[p] = v

        def pull(i):
            l = i << 1
            r = l | 1
            if LC[r] == -1:
                L[i] = L[l]; P[i] = P[l]; Sf[i] = Sf[l]; B[i] = B[l]
                LC[i] = LC[l]; RC[i] = RC[l]
                return
            if LC[l] == -1:
                L[i] = L[r]; P[i] = P[r]; Sf[i] = Sf[r]; B[i] = B[r]
                LC[i] = LC[r]; RC[i] = RC[r]
                return
            L[i] = L[l] + L[r]
            LC[i] = LC[l]
            RC[i] = RC[r]
            if RC[l] == LC[r]:
                b = B[l] if B[l] > B[r] else B[r]
                t = Sf[l] + P[r]
                B[i] = t if t > b else b
                P[i] = P[l] + P[r] if P[l] == L[l] else P[l]
                Sf[i] = Sf[r] + Sf[l] if Sf[r] == L[r] else Sf[r]
            else:
                B[i] = B[l] if B[l] > B[r] else B[r]
                P[i] = P[l]
                Sf[i] = Sf[r]

        for i in range(N - 1, 0, -1):
            pull(i)
        res = []
        for ch, idx in zip(queryCharacters, queryIndices):
            p = N + idx
            v = ord(ch)
            LC[p] = RC[p] = v
            p >>= 1
            while p:
                pull(p)
                p >>= 1
            res.append(B[1])
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 6 行：`while N < n:` |
| 分支 | 9 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 26 行 `return`；第 30 行 `return` |

代码的骨架是“维护 树与递归 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对树高归纳：叶子直接成立；若所有子树答案正确，则父节点按定义合并后正确。

## 八、复杂度分析

- **时间**：O(n)（每个节点访问常数次）或 O(n log n)
- **空间**：O(h) 递归栈，h 为树高

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空节点
- 单节点
- 递归深度与栈溢出

## 十、算法地图

```mermaid
flowchart LR
    A["读题：由单个字符重复的最长子字符串"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

