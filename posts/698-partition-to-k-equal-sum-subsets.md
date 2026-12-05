---
title: "698. 划分为k个相等的子集"
problem_id: "698"
slug: "partition-to-k-equal-sum-subsets"
difficulty: "中等"
category: "动态规划"
tags: ["位运算", "记忆化", "数组", "动态规划", "回溯", "位掩码"]
language: "Python 3"
source: "https://leetcode.cn/problems/partition-to-k-equal-sum-subsets/"
generated: "2026-12-05"
---

# 698. 划分为k个相等的子集

> **难度**：中等　**主题**：位运算 · 记忆化 · 数组 · 动态规划 · 回溯 · 位掩码　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/partition-to-k-equal-sum-subsets/)

## 一、题意与约束

给定一个整数数组 `nums` 和一个正整数 `k`，找出是否有可能把这个数组分成 `k` 个非空子集，其总和都相等。

<strong>示例 1：</strong>

```
输入： nums = [4, 3, 2, 3, 5, 2, 1], k = 4
输出： True
说明： 有可能将其分成 4 个子集（5），（1,4），（2,3），（2,3）等于总和。
```

<strong>示例 2:</strong>

```
输入: nums = [1,2,3,4], k = 3
输出: false
```

<strong>提示：</strong>

- `1 <= k <= len(nums) <= 16`

- `0 < nums[i] < 10000`

- 每个元素的频率在 `[1,4]` 范围内

## 二、思考过程

先抓住题目的对象与目标：**划分为k个相等的子集**。它被标记为「位运算、记忆化、数组、动态规划」，难度为「中等」。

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
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        total = sum(nums)
        if total % k:
            return False
        target = total // k
        nums.sort(reverse=True)
        if nums[0] > target:
            return False
        used = [False]*len(nums)
        memo = {}

        def dfs(start, cur, groups):
            if groups == k - 1:
                return True
            key = (tuple(used), cur)
            if key in memo:
                return memo[key]
            if cur == target:
                memo[key] = dfs(0, 0, groups+1)
                return memo[key]
            for i in range(start, len(nums)):
                if used[i] or cur + nums[i] > target:
                    continue
                if i > start and nums[i] == nums[i-1] and not used[i-1]:
                    continue
                used[i] = True
                if dfs(i+1, cur+nums[i], groups):
                    used[i] = False
                    memo[key] = True
                    return True
                used[i] = False
            memo[key] = False
            return False

        return dfs(0, 0, 0)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 22 行：`for i in range(start, len(nums)):` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引；搜索函数展开状态空间 |
| 返回 | 第 5 行 `return False`；第 9 行 `return False` |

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
    A["读题：划分为k个相等的子集"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

