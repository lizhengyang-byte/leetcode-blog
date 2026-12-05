---
title: "3261. 统计满足 K 约束的子字符串数量 II"
problem_id: "3261"
slug: "count-substrings-that-satisfy-k-constraint-ii"
difficulty: "困难"
category: "二分查找"
tags: ["数组", "字符串", "二分查找", "前缀和", "滑动窗口"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-substrings-that-satisfy-k-constraint-ii/"
generated: "2026-12-05"
---

# 3261. 统计满足 K 约束的子字符串数量 II

> **难度**：困难　**主题**：数组 · 字符串 · 二分查找 · 前缀和 · 滑动窗口　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-substrings-that-satisfy-k-constraint-ii/)

## 一、题意与约束

给你一个 <strong>二进制</strong> 字符串 `s` 和一个整数 `k`。

另给你一个二维整数数组 `queries` ，其中 `queries[i] = [l<sub>i</sub>, r<sub>i</sub>]` 。

如果一个 <strong>二进制字符串</strong> 满足以下任一条件，则认为该字符串满足 <strong>k 约束</strong>：

- 字符串中 `0` 的数量最多为 `k`。

- 字符串中 `1` 的数量最多为 `k`。

返回一个整数数组 `answer` ，其中 `answer[i]` 表示 `s[l<sub>i</sub>..r<sub>i</sub>]` 中满足 <strong>k 约束</strong> 的 子字符串 的数量。

<strong>示例 1：</strong>

<strong>输入：</strong>s = "0001111", k = 2, queries = [[0,6]]

<strong>输出：</strong>[26]

<strong>解释：</strong>

对于查询 `[0, 6]`， `s[0..6] = "0001111"` 的所有子字符串中，除 `s[0..5] = "000111"` 和 `s[0..6] = "0001111"` 外，其余子字符串都满足 k 约束。

<strong>示例 2：</strong>

<strong>输入：</strong>s = "010101", k = 1, queries = [[0,5],[1,4],[2,3]]

<strong>输出：</strong>[15,9,3]

<strong>解释：</strong>

`s` 的所有子字符串中，长度大于 3 的子字符串都不满足 k 约束。

<strong>提示：</strong>

- `1 <= s.length <= 10⁵`

- `s[i]` 是 `'0'` 或 `'1'`

- `1 <= k <= s.length`

- `1 <= queries.length <= 10⁵`

- `queries[i] == [l<sub>i</sub>, r<sub>i</sub>]`

- `0 <= l<sub>i</sub><= r<sub>i</sub>< s.length`

- 所有查询互不相同

## 二、思考过程

先抓住题目的对象与目标：**统计满足 K 约束的子字符串数量 II**。它被标记为「数组、字符串、二分查找、前缀和」，难度为「困难」。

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
    def countKConstraintSubstrings(self, s: str, k: int, queries: List[List[int]]) -> List[int]:
        n = len(s)
        INF = n + 1
        e = [INF] * n
        # two pointers to find minimal end with >= k+1 zeros and >= k+1 ones
        j = 0
        z = 0
        o = 0
        need = k + 1
        for i in range(n):
            if j < i:
                j = i
                z = 0
                o = 0
            while j < n and not (z >= need and o >= need):
                if s[j] == '0':
                    z += 1
                else:
                    o += 1
                j += 1
            if z >= need and o >= need:
                e[i] = j - 1
            if s[i] == '0':
                z -= 1
            else:
                o -= 1
        # e is non-decreasing where finite; make it monotone sentinel
        # prefix sums of e (treat INF as INF)
        pre = [0] * (n + 1)
        for i in range(n):
            pre[i + 1] = pre[i] + (e[i] if e[i] != INF else 0)
        res = []
        for l, r in queries:
            total = (r - l + 1) * (r - l + 2) // 2
            # find last index t in [l, r] with e[t] <= r
            lo, hi = l, r + 1
            while lo < hi:
                mid = (lo + hi) // 2
                if e[mid] <= r:
                    lo = mid + 1
                else:
                    hi = mid
            t = lo - 1
            if t >= l:
                cnt = t - l + 1
                bad = cnt * (r + 1) - (pre[t + 1] - pre[l])
            else:
                bad = 0
            res.append(total - bad)
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 12 行：`for i in range(n):` |
| 分支 | 11 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 52 行 `return res` |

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
    A["读题：统计满足 K 约束的子字符串数量 II"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

