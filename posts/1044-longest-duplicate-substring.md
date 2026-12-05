---
title: "1044. 最长重复子串"
problem_id: "1044"
slug: "longest-duplicate-substring"
difficulty: "困难"
category: "二分查找"
tags: ["字符串", "二分查找", "后缀数组", "Suffix Tree", "滑动窗口", "哈希函数", "滚动哈希", "Boyer–Moore 算法", "扩展 KMP", "Suffix Automato"]
language: "Python 3"
source: "https://leetcode.cn/problems/longest-duplicate-substring/"
generated: "2026-12-05"
---

# 1044. 最长重复子串

> **难度**：困难　**主题**：字符串 · 二分查找 · 后缀数组 · Suffix Tree · 滑动窗口 · 哈希函数 · 滚动哈希 · Boyer–Moore 算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/longest-duplicate-substring/)

## 一、题意与约束

给你一个字符串 `s` ，考虑其所有 <em>重复子串</em> ：即 `s` 的（连续）子串，在 `s` 中出现 2 次或更多次。这些出现之间可能存在重叠。

返回 <strong>任意一个</strong> 可能具有最长长度的重复子串。如果 `s` 不含重复子串，那么答案为 `""` 。

<strong>示例 1：</strong>

```
输入：s = "banana"
输出："ana"
```

<strong>示例 2：</strong>

```
输入：s = "abcd"
输出：""
```

<strong>提示：</strong>

- `2 <= s.length <= 3 * 10⁴`

- `s` 由小写英文字母组成

## 二、思考过程

先抓住题目的对象与目标：**最长重复子串**。它被标记为「字符串、二分查找、后缀数组、Suffix Tree」，难度为「困难」。

第一层思考：答案空间具有单调性：若某个候选可行，则比它更保守的候选也可行（或反之）。于是不必逐项枚举，只需维护一个始终包含答案的区间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **二分查找**。形式化建模如下：

设候选域为有序集合 $A$，谓词 $P:A\to\lbrace 0,1\rbrace$ 单调：$P(x)=1\Rightarrow P(y)=1\ (y\ge x)$。二分维护区间 $[L,R]$，并保持“答案始终在区间内”的不变量：
$$L\le x^{*}<R,\qquad mid=\left\lfloor\frac{L+R}{2}\right\rfloor.$$
每轮排除一半，区间长度满足 $R-L\le 2^{-t}(R_0-L_0)$，故至多 $O(\log n)$ 轮。

![二分查找结构示意图](../assets/diagrams/binary.svg)

*图：区间折半：每轮排除一半候选。*

## 四、算法设计

1. 确定单调谓词
2. 设定闭/半开区间
3. 循环折半并保持不变量
4. 返回边界答案

## 五、代码实现

```python3
class Solution:
    def longestDupSubstring(self, s):
        n = len(s)
        MOD = (1 << 61) - 1
        BASE = 131
        vals = [ord(c) for c in s]
        def check(L):
            if L == 0:
                return 0
            power = pow(BASE, L, MOD)
            h = 0
            for i in range(L):
                h = (h * BASE + vals[i]) % MOD
            seen = {h: 0}
            i = 1
            while i + L <= n:
                h = (h * BASE - vals[i - 1] * power + vals[i + L - 1]) % MOD
                if h in seen:
                    p = seen[h]
                    if s[p:p + L] == s[i:i + L]:
                        return i
                seen[h] = i
                i += 1
            return -1
        lo, hi = 0, n - 1
        start = 0
        length = 0
        while lo <= hi:
            mid = (lo + hi) // 2
            pos = check(mid)
            if pos != -1:
                start = pos
                length = mid
                lo = mid + 1
            else:
                hi = mid - 1
        return s[start:start + length]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 6 行：`vals = [ord(c) for c in s]` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 9 行 `return 0`；第 21 行 `return i` |

代码的骨架是“维护 二分查找 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

不变量：答案始终位于当前区间。折半时被排除的一半不可能含答案，归纳得区间收敛到唯一答案。

## 八、复杂度分析

- **时间**：O(log n) 量级（每次把候选区间折半）
- **空间**：O(1) 或 O(log n)（取决于是否保留辅助数组）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 区间取闭还是半开
- `mid` 是否可能死循环
- 谓词等号边界

## 十、算法地图

```mermaid
flowchart LR
    A["读题：最长重复子串"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

