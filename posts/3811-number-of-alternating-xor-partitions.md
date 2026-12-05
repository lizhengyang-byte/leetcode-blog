---
title: "3811. 交替按位异或分割的数目"
problem_id: "3811"
slug: "number-of-alternating-xor-partitions"
difficulty: "中等"
category: "动态规划"
tags: ["位运算", "数组", "哈希表", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/number-of-alternating-xor-partitions/"
generated: "2026-12-05"
---

# 3811. 交替按位异或分割的数目

> **难度**：中等　**主题**：位运算 · 数组 · 哈希表 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/number-of-alternating-xor-partitions/)

## 一、题意与约束

给你一个整数数组 `nums` 以及两个 <strong>互不相同</strong> 的整数 `target1` 和 `target2`。

`nums` 的一个 <strong>分割</strong> 是指将其划分为一个或多个 <strong>连续且非空</strong> 的块，这些块在不重叠的情况下覆盖整个数组。

如果一个分割中各块元素的 <strong>按位异或</strong> 结果在 `target1` 和 `target2` 之间 <strong>交替</strong> 出现，且以 `target1` 开始，则称该分割是 <strong>有效的</strong>。

形式上，对于块 `b1`, `b2`, ... ：

- `XOR(b1) = target1`

- `XOR(b2) = target2`（如果存在）

- `XOR(b3) = target1`，以此类推。

返回 `nums` 的有效分割方案数，结果对 `10⁹+ 7` 取余。

<strong>注意：</strong> 如果单个块的 <strong>按位异或</strong>结果等于 `target1`，则该分割也是有效的。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [2,3,1,4], target1 = 1, target2 = 5

<strong>输出：</strong> 1

<strong>解释：</strong>

- `[2, 3]` 的异或结果是 1，匹配 `target1`。

- 剩余块 `[1, 4]` 的异或结果是 5，匹配 `target2`。

- 这是唯一有效的交替分割方案，因此答案为 1。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [1,0,0], target1 = 1, target2 = 0

<strong>输出：</strong> 3

<strong>解释：</strong>

- `[1, 0, 0]` 的异或结果是 1，匹配 `target1`。

- `[1]` 和 `[0, 0]` 的异或结果分别是 1 和 0，匹配 `target1` 和 `target2`。

- `[1, 0]` 和 `[0]` 的异或结果分别是 1 和 0，匹配 `target1` 和 `target2`。

- 因此，答案为 3。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [7], target1 = 1, target2 = 7

<strong>输出：</strong> 0

<strong>解释：</strong>

- `[7]` 的异或结果是 7，与 `target1` 不匹配，因此不存在有效的分割方案。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `0 <= nums[i], target1, target2 <= 10⁵`

- `target1 != target2`

## 二、思考过程

先抓住题目的对象与目标：**交替按位异或分割的数目**。它被标记为「位运算、数组、哈希表、动态规划」，难度为「中等」。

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
from typing import List
from collections import defaultdict

MOD = 10**9 + 7

class Solution:
    def alternatingXOR(self, nums: List[int], target1: int, target2: int) -> int:
        F = {0: 1}
        G = {0: 0}
        pref = 0
        cf = cg = 0
        for x in nums:
            pref ^= x
            cg = F.get(pref ^ target1, 0) % MOD
            cf = G.get(pref ^ target2, 0) % MOD
            F[pref] = (F.get(pref, 0) + cf) % MOD
            G[pref] = (G.get(pref, 0) + cg) % MOD
        return (cf + cg) % MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 6 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 12 行：`for x in nums:` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 18 行 `return (cf + cg) % MOD` |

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
    A["读题：交替按位异或分割的数目"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

