---
title: "3434. 子数组操作后的最大频率"
problem_id: "3434"
slug: "maximum-frequency-after-subarray-operation"
difficulty: "中等"
category: "动态规划"
tags: ["贪心", "数组", "哈希表", "动态规划", "枚举", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-frequency-after-subarray-operation/"
generated: "2026-12-05"
---

# 3434. 子数组操作后的最大频率

> **难度**：中等　**主题**：贪心 · 数组 · 哈希表 · 动态规划 · 枚举 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-frequency-after-subarray-operation/)

## 一、题意与约束

给你一个长度为 `n` 的数组 `nums` ，同时给你一个整数 `k` 。

你可以对 `nums` 执行以下操作 <strong>一次</strong> ：

- 选择一个子数组 `nums[i..j]` ，其中 `0 <= i <= j <= n - 1` 。

- 选择一个整数 `x` 并将 `nums[i..j]` 中 <strong>所有</strong> 元素都增加 `x` 。

请你返回执行以上操作以后数组中 `k` 出现的 <strong>最大</strong> 频率。

<strong>子数组</strong><strong></strong>是一个数组中一段连续 <strong>非空</strong> 的元素序列。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [1,2,3,4,5,6], k = 1

<strong>输出：</strong>2

<strong>解释：</strong>

将 `nums[2..5]` 增加 -5 后，1 在数组 `[1, 2, -2, -1, 0, 1]` 中的频率为最大值 2 。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [10,2,3,4,5,5,4,3,2,2], k = 10

<strong>输出：</strong>4

<strong>解释：</strong>

将 `nums[1..9]` 增加 8 以后，10 在数组 `[10, 10, 11, 12, 13, 13, 12, 11, 10, 10]` 中的频率为最大值 4 。

<strong>提示：</strong>

- `1 <= n == nums.length <= 10⁵`

- `1 <= nums[i] <= 50`

- `1 <= k <= 50`

## 二、思考过程

先抓住题目的对象与目标：**子数组操作后的最大频率**。它被标记为「贪心、数组、哈希表、动态规划」，难度为「中等」。

第一层思考：把“求一个最优值/方案数”转成“求一组状态的值”。先确定最后一步从哪里来，再倒推状态转移；用表格保存重叠子问题的答案，避免重复搜索。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **动态规划**。形式化建模如下：

设状态集合为 $S$，$dp[s]$ 表示到达状态 $s$ 的最优值或方案数。转移写作
$$dp[s]=\operatorname*{opt}_{t\in \operatorname{pre}(s)}\lbrace dp[t]\oplus w(t,s)\rbrace,$$
其中 $\operatorname{pre}(s)$ 是前驱集合，$\oplus$ 依题意取加、取最小或计数相加。初始状态满足 $dp[s_0]=base$，最终答案是目标状态的值。

![动态规划结构示意图](../assets/diagrams/dp.svg)

*图：状态依赖图：先算前驱，再算当前状态。*

## 四、算法设计

1. 定义状态与答案的对应关系
2. 写出转移方程和初值
3. 按依赖顺序递推
4. 从目标状态取答案

## 五、代码实现

```python3
class Solution:
    def maxFrequency(self, nums: List[int], k: int) -> int:
        total_k = sum(1 for v in nums if v == k)
        base = total_k
        if base == 0 and True:
            base = 0
        delta = 0
        stored = {}
        best = 0
        for v in nums:
            if v == k:
                delta += 1
            else:
                cur = stored.get(v, 0) - delta
                cur = max(cur, 0) + 1
                stored[v] = cur + delta
                if cur > best:
                    best = cur
        return total_k + best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 3 行：`total_k = sum(1 for v in nums if v == k)` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 19 行 `return total_k + best` |

代码的骨架是“维护 动态规划 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

归纳假设：所有前驱状态的最优值已正确。转移枚举了到达当前状态的最后一步，故不漏解；取最优或计数相加保持最优性/计数完备性。

## 八、复杂度分析

- **时间**：O(状态数 × 单状态转移数)，常见为 O(n)、O(n²) 或 O(n·W)
- **空间**：O(状态数)，可用滚动数组压缩

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 初始化是否覆盖空状态/长度为 1 的状态
- 转移顺序是否保证前驱先算
- 答案取最大值还是计数相加

## 十、算法地图

```mermaid
flowchart LR
    A["读题：子数组操作后的最大频率"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

