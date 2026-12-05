---
title: "3398. 字符相同的最短子字符串 I"
problem_id: "3398"
slug: "smallest-substring-with-identical-characters-i"
difficulty: "困难"
category: "二分查找"
tags: ["数组", "二分查找", "枚举"]
language: "Python 3"
source: "https://leetcode.cn/problems/smallest-substring-with-identical-characters-i/"
generated: "2026-12-05"
---

# 3398. 字符相同的最短子字符串 I

> **难度**：困难　**主题**：数组 · 二分查找 · 枚举　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/smallest-substring-with-identical-characters-i/)

## 一、题意与约束

给你一个长度为 `n` 的二进制字符串 `s` 和一个整数 `numOps`。

你可以对 `s` 执行以下操作，<strong>最多</strong> `numOps` 次：

- 选择任意下标 `i`（其中 `0 <= i < n`），并 <strong>翻转</strong> `s[i]`，即如果 `s[i] == '1'`，则将 `s[i]` 改为 `'0'`，反之亦然。

你需要 <strong>最小化</strong> `s` 的最长 <strong>相同子字符串</strong> 的长度，<strong>相同子字符串</strong>是指子字符串中的所有字符都 <strong>相同</strong>。

返回执行所有操作后可获得的 <strong>最小</strong>长度。

<strong>示例 1：</strong>

<strong>输入:</strong> s = "000001", numOps = 1

<strong>输出:</strong> 2

<strong>解释:</strong> 

将 `s[2]` 改为 `'1'`，`s` 变为 `"001001"`。最长的所有字符相同的子串为 `s[0..1]` 和 `s[3..4]`。

<strong>示例 2：</strong>

<strong>输入:</strong> s = "0000", numOps = 2

<strong>输出:</strong> 1

<strong>解释:</strong> 

将 `s[0]` 和 `s[2]` 改为 `'1'`，`s` 变为 `"1010"`。

<strong>示例 3：</strong>

<strong>输入:</strong> s = "0101", numOps = 0

<strong>输出:</strong> 1

<strong>提示：</strong>

- `1 <= n == s.length <= 1000`

- `s` 仅由 `'0'` 和 `'1'` 组成。

- `0 <= numOps <= n`

## 二、思考过程

先抓住题目的对象与目标：**字符相同的最短子字符串 I**。它被标记为「数组、二分查找、枚举」，难度为「困难」。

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
    def minLength(self, s: str, numOps: int) -> int:
        n = len(s)
        runs = []
        cur = 1
        for i in range(1, n):
            if s[i] == s[i - 1]:
                cur += 1
            else:
                runs.append(cur)
                cur = 1
        runs.append(cur)
        def ok(x):
            if x == 1:
                c0 = 0
                for i, ch in enumerate(s):
                    exp = '0' if i % 2 == 0 else '1'
                    if ch != exp:
                        c0 += 1
                return min(c0, n - c0) <= numOps
            cost = 0
            for L in runs:
                cost += L // (x + 1)
            return cost <= numOps
        lo, hi = 1, n
        while lo < hi:
            mid = (lo + hi) // 2
            if ok(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 6 行：`for i in range(1, n):` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 20 行 `return min(c0, n - c0) <= numOps`；第 24 行 `return cost <= numOps` |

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
    A["读题：字符相同的最短子字符串 I"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。


## 十二、深读：从会写到写对

这道题适合作为 **二分查找** 的迁移训练。深读要把“找值”提升为“找边界”。定义谓词 $P$，把答案写成第一个满足 $P$ 的位置；循环不变量写成 $L<x^{*}<R$ 或 $L\le x^{*}\le R$。区间开闭、mid 取整和返回位置必须由同一个不变量推出，而不是背模板。

把当前解法拆成三层：

1. **表示层**：输入被压缩成什么状态？状态必须足够小，且能区分不同答案。
2. **转移层**：每一步只改变常数个状态；若一次改变太多，说明状态定义还不够抽象。
3. **证明层**：用「初始成立 → 转移保持 → 终止给出答案」三段式检查，而不是只靠样例。

进一步追问：如果数据规模扩大十倍，当前最昂贵的操作是什么？能否用预处理、单调性、空间换时间或在线维护把它压掉？把答案写进代码注释，下一篇同类题就能直接复用这套骨架。
