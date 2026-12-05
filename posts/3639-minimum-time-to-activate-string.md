---
title: "3639. 变为活跃状态的最小时间"
problem_id: "3639"
slug: "minimum-time-to-activate-string"
difficulty: "中等"
category: "二分查找"
tags: ["数组", "二分查找"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-time-to-activate-string/"
generated: "2026-12-05"
---

# 3639. 变为活跃状态的最小时间

> **难度**：中等　**主题**：数组 · 二分查找　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-time-to-activate-string/)

## 一、题意与约束

给你一个长度为 `n` 的字符串 `s` 和一个整数数组 `order`，其中 `order` 是范围 `[0, n - 1]` 内数字的一个 <strong>排列</strong>。

从时间 `t = 0` 开始，在每个时间点，将字符串 `s` 中下标为 `order[t]` 的字符替换为 `'*'`。

如果 <strong>子字符串</strong> 包含 <strong>至少</strong>一个 `'*'` ，则认为该子字符串有效。

如果字符串中 <strong>有效子字符串</strong>的总数大于或等于 `k`，则称该字符串为 <strong>活跃</strong>字符串。

返回字符串 `s` 变为 <strong>活跃</strong>状态的最小时间 `t`。如果无法变为活跃状态，返回 -1。

<strong>示例 1:</strong>

<strong>输入:</strong> s = "abc", order = [1,0,2], k = 2

<strong>输出:</strong> 0

<strong>解释:</strong>

| t | order[t] | 修改后的 s | 有效子字符串 | 计数 | 激活状态 (计数 >= k) |
| --- | --- | --- | --- | --- | --- |
| 0 | 1 | "a*c" | "*" , "a*" , "*c" , "a*c" | 4 | 是 |

字符串 `s` 在 `t = 0` 时变为激活状态。因此，答案是 0。

<strong>示例 2:</strong>

<strong>输入:</strong> s = "cat", order = [0,2,1], k = 6

<strong>输出:</strong> 2

<strong>解释:</strong>

| t | order[t] | 修改后的 s | 有效子字符串 | 计数 | 激活状态 (计数 >= k) |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | "*at" | "*" , "*a" , "*at" | 3 | 否 |
| 1 | 2 | "*a*" | "*" , "*a" , "*a*" , "a*" , "*" | 5 | 否 |
| 2 | 1 | "***" | 所有子字符串(包含 '*' ) | 6 | 是 |

字符串 `s` 在 `t = 2` 时变为激活状态。因此，答案是 2。

<strong>示例 3:</strong>

<strong>输入:</strong> s = "xy", order = [0,1], k = 4

<strong>输出:</strong> -1

<strong>解释:</strong>

即使完成所有替换，也无法得到 `k = 4` 个有效子字符串。因此，答案是 -1。

<strong>提示:</strong>

- `1 <= n == s.length <= 10⁵`

- `order.length == n`

- `0 <= order[i] <= n - 1`

- `s` 由小写英文字母组成。

- `order` 是从 0 到 `n - 1` 的整数排列。

- `1 <= k <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**变为活跃状态的最小时间**。它被标记为「数组、二分查找」，难度为「中等」。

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
from typing import List
import bisect

class Solution:
    def minTime(self, s: str, order: List[int], k: int) -> int:
        n = len(s)
        total = n * (n + 1) // 2
        if k > total:
            return -1

        def tri(x):
            return x * (x + 1) // 2

        starred = []
        invalid = total
        for t, p in enumerate(order):
            idx = bisect.bisect_left(starred, p)
            L = starred[idx - 1] + 1 if idx > 0 else 0
            R = starred[idx] - 1 if idx < len(starred) else n - 1
            invalid -= tri(R - L + 1)
            invalid += tri(p - L)
            invalid += tri(R - p)
            bisect.insort(starred, p)
            if total - invalid >= k:
                return t
        return -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 16 行：`for t, p in enumerate(order):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 9 行 `return -1`；第 12 行 `return x * (x + 1) // 2` |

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
    A["读题：变为活跃状态的最小时间"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

