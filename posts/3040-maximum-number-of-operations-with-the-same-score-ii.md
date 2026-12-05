---
title: "3040. 相同分数的最大操作数目 II"
problem_id: "3040"
slug: "maximum-number-of-operations-with-the-same-score-ii"
difficulty: "中等"
category: "动态规划"
tags: ["记忆化", "数组", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-number-of-operations-with-the-same-score-ii/"
generated: "2026-12-05"
---

# 3040. 相同分数的最大操作数目 II

> **难度**：中等　**主题**：记忆化 · 数组 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-number-of-operations-with-the-same-score-ii/)

## 一、题意与约束

给你一个整数数组 `nums` ，如果 `nums` <strong>至少</strong> 包含 `2` 个元素，你可以执行以下操作中的 <strong>任意</strong> 一个：

- 选择 `nums` 中最前面两个元素并且删除它们。

- 选择 `nums` 中最后两个元素并且删除它们。

- 选择 `nums` 中第一个和最后一个元素并且删除它们。

一次操作的 <strong>分数</strong> 是被删除元素的和。

在确保<strong>所有操作分数相同</strong> 的前提下，请你求出 <strong>最多</strong> 能进行多少次操作。

请你返回按照上述要求 <strong>最多</strong> 可以进行的操作次数。

<strong>示例 1：</strong>

```
输入：nums = [3,2,1,2,3,4]
输出：3
解释：我们执行以下操作：
- 删除前两个元素，分数为 3 + 2 = 5 ，nums = [1,2,3,4] 。
- 删除第一个元素和最后一个元素，分数为 1 + 4 = 5 ，nums = [2,3] 。
- 删除第一个元素和最后一个元素，分数为 2 + 3 = 5 ，nums = [] 。
由于 nums 为空，我们无法继续进行任何操作。
```

<strong>示例 2：</strong>

```
输入：nums = [3,2,6,1,4]
输出：2
解释：我们执行以下操作：
- 删除前两个元素，分数为 3 + 2 = 5 ，nums = [6,1,4] 。
- 删除最后两个元素，分数为 1 + 4 = 5 ，nums = [6] 。
至多进行 2 次操作。
```

<strong>提示：</strong>

- `2 <= nums.length <= 2000`

- `1 <= nums[i] <= 1000`

## 二、思考过程

先抓住题目的对象与目标：**相同分数的最大操作数目 II**。它被标记为「记忆化、数组、动态规划」，难度为「中等」。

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


class Solution:
    def maxOperations(self, nums: List[int]) -> int:
        n = len(nums)
        cand = {nums[0] + nums[1], nums[0] + nums[-1], nums[-2] + nums[-1]}

        def best(score):
            dp = [[0] * (n + 1) for _ in range(n + 2)]
            for l in range(n - 1, -1, -1):
                for r in range(l + 1, n + 1):
                    v = 0
                    if r - l >= 2:
                        if nums[l] + nums[l + 1] == score:
                            v = max(v, 1 + dp[l + 2][r])
                        if nums[l] + nums[r - 1] == score:
                            v = max(v, 1 + dp[l + 1][r - 1])
                        if nums[r - 2] + nums[r - 1] == score:
                            v = max(v, 1 + dp[l][r - 2])
                    dp[l][r] = v
            return dp[0][n]

        return max(best(x) for x in cand)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 10 行：`dp = [[0] * (n + 1) for _ in range(n + 2)]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引 |
| 返回 | 第 22 行 `return dp[0][n]`；第 24 行 `return max(best(x) for x in cand)` |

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
    A["读题：相同分数的最大操作数目 II"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

