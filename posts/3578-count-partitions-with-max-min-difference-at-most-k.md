---
title: "3578. 统计极差最大为 K 的分割方式数"
problem_id: "3578"
slug: "count-partitions-with-max-min-difference-at-most-k"
difficulty: "中等"
category: "动态规划"
tags: ["队列", "数组", "动态规划", "前缀和", "滑动窗口", "Monotonic Queue"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-partitions-with-max-min-difference-at-most-k/"
generated: "2026-12-05"
---

# 3578. 统计极差最大为 K 的分割方式数

> **难度**：中等　**主题**：队列 · 数组 · 动态规划 · 前缀和 · 滑动窗口 · Monotonic Queue　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-partitions-with-max-min-difference-at-most-k/)

## 一、题意与约束

给你一个整数数组 `nums` 和一个整数 `k`。你的任务是将 `nums` 分割成一个或多个 <strong>非空</strong>的连续子段，使得每个子段的 <strong>最大值</strong>与 <strong>最小值</strong>之间的差值 <strong>不超过</strong> `k`。

返回在此条件下将 `nums` 分割的总方法数。

由于答案可能非常大，返回结果需要对 `10⁹+ 7` 取余数。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [9,4,1,3,7], k = 4

<strong>输出：</strong> 6

<strong>解释：</strong>

共有 6 种有效的分割方式，使得每个子段中的最大值与最小值之差不超过 `k = 4`：

- `[[9], [4], [1], [3], [7]]`

- `[[9], [4], [1], [3, 7]]`

- `[[9], [4], [1, 3], [7]]`

- `[[9], [4, 1], [3], [7]]`

- `[[9], [4, 1], [3, 7]]`

- `[[9], [4, 1, 3], [7]]`

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [3,3,4], k = 0

<strong>输出：</strong> 2

<strong>解释：</strong>

共有 2 种有效的分割方式，满足给定条件：

- `[[3], [3], [4]]`

- `[[3, 3], [4]]`

<strong>提示：</strong>

- `2 <= nums.length <= 5 * 10⁴`

- `1 <= nums[i] <= 10⁹`

- `0 <= k <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**统计极差最大为 K 的分割方式数**。它被标记为「队列、数组、动态规划、前缀和」，难度为「中等」。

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
    def countPartitions(self, nums: List[int], k: int) -> int:
        MOD = 10 ** 9 + 7
        n = len(nums)
        from collections import deque
        pre = [0] * (n + 2)
        pre[1] = 1
        mxq = deque()
        mnq = deque()
        l = 0
        for r in range(n):
            while mxq and nums[mxq[-1]] <= nums[r]:
                mxq.pop()
            mxq.append(r)
            while mnq and nums[mnq[-1]] >= nums[r]:
                mnq.pop()
            mnq.append(r)
            while nums[mxq[0]] - nums[mnq[0]] > k:
                l += 1
                while mxq and mxq[0] < l:
                    mxq.popleft()
                while mnq and mnq[0] < l:
                    mnq.popleft()
            d = (pre[r + 1] - pre[l]) % MOD
            pre[r + 2] = (pre[r + 1] + d) % MOD
        return (pre[n + 1] - pre[n]) % MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 11 行：`for r in range(n):` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；队列控制搜索顺序 |
| 返回 | 第 26 行 `return (pre[n + 1] - pre[n]) % MOD` |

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
    A["读题：统计极差最大为 K 的分割方式数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

