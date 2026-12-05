---
title: "1802. 有界数组中指定下标处的最大值"
problem_id: "1802"
slug: "maximum-value-at-a-given-index-in-a-bounded-array"
difficulty: "中等"
category: "二分查找"
tags: ["贪心", "数学", "二分查找"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-value-at-a-given-index-in-a-bounded-array/"
generated: "2026-12-05"
---

# 1802. 有界数组中指定下标处的最大值

> **难度**：中等　**主题**：贪心 · 数学 · 二分查找　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-value-at-a-given-index-in-a-bounded-array/)

## 一、题意与约束

给你三个正整数 `n`、`index` 和 `maxSum` 。你需要构造一个同时满足下述所有条件的数组 `nums`（下标 <strong>从 0 开始</strong> 计数）：

- `nums.length == n`

- `nums[i]` 是 <strong>正整数</strong> ，其中 `0 <= i < n`

- `abs(nums[i] - nums[i+1]) <= 1` ，其中 `0 <= i < n-1`

- `nums` 中所有元素之和不超过 `maxSum`

- `nums[index]` 的值被 <strong>最大化</strong>

返回你所构造的数组中的 `nums[index]` 。

注意：`abs(x)` 等于 `x` 的前提是 `x >= 0` ；否则，`abs(x)` 等于 `-x` 。

<strong>示例 1：</strong>

```
输入：n = 4, index = 2, maxSum = 6
输出：2
解释：数组 [1,1,2,1] 和 [1,2,2,1] 满足所有条件。不存在其他在指定下标处具有更大值的有效数组。
```

<strong>示例 2：</strong>

```
输入：n = 6, index = 1, maxSum = 10
输出：3
```

<strong>提示：</strong>

- `1 <= n <= maxSum <= 10⁹`

- `0 <= index < n`

## 二、思考过程

先抓住题目的对象与目标：**有界数组中指定下标处的最大值**。它被标记为「贪心、数学、二分查找」，难度为「中等」。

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
    def maxValue(self, n, index, maxSum):
        def side_sum(length, peak):
            # sum of values decreasing from peak-1 with floor 1, `length` items
            if length <= 0:
                return 0
            if peak - 1 >= length:
                lo = peak - length
                return (peak - 1 + lo) * length // 2
            d = peak - 1
            return (1 + d) * d // 2 + (length - d)
        def total(peak):
            return peak + side_sum(index, peak) + side_sum(n - index - 1, peak)
        lo, hi = 1, maxSum
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if total(mid) <= maxSum:
                lo = mid
            else:
                hi = mid - 1
        return lo

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 15 行：`while lo < hi:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 6 行 `return 0`；第 9 行 `return (peak - 1 + lo) * length // 2` |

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
    A["读题：有界数组中指定下标处的最大值"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

