---
title: "3366. 最小数组和"
problem_id: "3366"
slug: "minimum-array-sum"
difficulty: "中等"
category: "动态规划"
tags: ["数组", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-array-sum/"
generated: "2026-12-05"
---

# 3366. 最小数组和

> **难度**：中等　**主题**：数组 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-array-sum/)

## 一、题意与约束

给你一个整数数组 `nums` 和三个整数 `k`、`op1` 和 `op2`。

你可以对 `nums` 执行以下操作：

- <strong>操作 1</strong>：选择一个下标 `i`，将 `nums[i]` 除以 2，并 <strong>向上取整</strong>到最接近的整数。你最多可以执行此操作 `op1` 次，并且每个下标最多只能执行<strong>一次</strong>。

- <strong>操作 2</strong>：选择一个下标 `i`，仅当 `nums[i]` 大于或等于 `k` 时，从 `nums[i]` 中减去 `k`。你最多可以执行此操作 `op2` 次，并且每个下标最多只能执行<strong>一次</strong>。

<strong>注意：</strong> 两种操作可以应用于同一下标，但每种操作最多只能应用一次。

返回在执行任意次数的操作后，`nums` 中所有元素的 <strong>最小</strong>可能 <strong>和</strong>。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [2,8,3,19,3], k = 3, op1 = 1, op2 = 1

<strong>输出：</strong> 23

<strong>解释：</strong>

- 对 `nums[1] = 8` 应用操作 2，使 `nums[1] = 5`。

- 对 `nums[3] = 19` 应用操作 1，使 `nums[3] = 10`。

- 结果数组变为 `[2, 5, 3, 10, 3]`，在应用操作后具有最小可能和 23。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [2,4,3], k = 3, op1 = 2, op2 = 1

<strong>输出：</strong> 3

<strong>解释：</strong>

- 对 `nums[0] = 2` 应用操作 1，使 `nums[0] = 1`。

- 对 `nums[1] = 4` 应用操作 1，使 `nums[1] = 2`。

- 对 `nums[2] = 3` 应用操作 2，使 `nums[2] = 0`。

- 结果数组变为 `[1, 2, 0]`，在应用操作后具有最小可能和 3。

<strong>提示：</strong>

- `1 <= nums.length <= 100`

- `0 <= nums[i] <= 10⁵`

- `0 <= k <= 10⁵`

- `0 <= op1, op2 <= nums.length`

## 二、思考过程

先抓住题目的对象与目标：**最小数组和**。它被标记为「数组、动态规划」，难度为「中等」。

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
    def minArraySum(self, nums: List[int], k: int, op1: int, op2: int) -> int:
        INF = 10**15
        dp = [[INF] * (op2 + 1) for _ in range(op1 + 1)]
        dp[0][0] = 0
        for x in nums:
            nd = [[INF] * (op2 + 1) for _ in range(op1 + 1)]
            h = (x + 1) // 2
            for a in range(op1 + 1):
                for b in range(op2 + 1):
                    v = dp[a][b]
                    if v >= INF:
                        continue
                    if v + x < nd[a][b]:
                        nd[a][b] = v + x
                    if a < op1:
                        if v + h < nd[a + 1][b]:
                            nd[a + 1][b] = v + h
                    if b < op2 and x >= k:
                        if v + x - k < nd[a][b + 1]:
                            nd[a][b + 1] = v + x - k
                    if a < op1 and b < op2:
                        # op1 then op2
                        y = h
                        z = y - k if y >= k else y
                        if v + z < nd[a + 1][b + 1]:
                            nd[a + 1][b + 1] = v + z
                        # op2 then op1
                        if x >= k:
                            y2 = (x - k + 1) // 2
                            if v + y2 < nd[a + 1][b + 1]:
                                nd[a + 1][b + 1] = v + y2
            dp = nd
        return min(min(row) for row in dp)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 4 行：`dp = [[INF] * (op2 + 1) for _ in range(op1 + 1)]` |
| 分支 | 11 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 34 行 `return min(min(row) for row in dp)` |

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
    A["读题：最小数组和"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

