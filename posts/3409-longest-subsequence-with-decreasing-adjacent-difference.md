---
title: "3409. 最长相邻绝对差递减子序列"
problem_id: "3409"
slug: "longest-subsequence-with-decreasing-adjacent-difference"
difficulty: "中等"
category: "动态规划"
tags: ["数组", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/longest-subsequence-with-decreasing-adjacent-difference/"
generated: "2026-12-05"
---

# 3409. 最长相邻绝对差递减子序列

> **难度**：中等　**主题**：数组 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/longest-subsequence-with-decreasing-adjacent-difference/)

## 一、题意与约束

给你一个整数数组 `nums` 。

你的任务是找到 `nums` 中的 <strong>最长子序列</strong> `seq` ，这个子序列中相邻元素的 <strong>绝对差</strong> 构成一个 <strong>非递增</strong> 整数序列。换句话说，`nums` 中的序列 `seq<sub>0</sub>`, `seq<sub>1</sub>`, `seq<sub>2</sub>`, ..., `seq<sub>m</sub>` 满足 `|seq<sub>1</sub>- seq<sub>0</sub>| >= |seq<sub>2</sub>- seq<sub>1</sub>| >= ... >= |seq<sub>m</sub>- seq<sub>m - 1</sub>|` 。

请你返回这个子序列的长度。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [16,6,3]

<strong>输出：</strong>3

<strong>解释：</strong>

最长子序列是 `[16, 6, 3]` ，相邻绝对差值为 `[10, 3]` 。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [6,5,3,4,2,1]

<strong>输出：</strong>4

<strong>解释：</strong>

最长子序列是 `[6, 4, 2, 1]` ，相邻绝对差值为 `[2, 2, 1]` 。

<strong>示例 3：</strong>

<strong>输入：</strong>nums = [10,20,10,19,10,20]

<strong>输出：</strong>5

<strong>解释：</strong>

最长子序列是 `[10, 20, 10, 19, 10]` ，相邻绝对差值为 `[10, 10, 9, 9]` 。

<strong>提示：</strong>

- `2 <= nums.length <= 10⁴`

- `1 <= nums[i] <= 300`

## 二、思考过程

先抓住题目的对象与目标：**最长相邻绝对差递减子序列**。它被标记为「数组、动态规划」，难度为「中等」。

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
    def longestSubsequence(self, nums: List[int]) -> int:
        V = 301
        best = [[0] * 301 for _ in range(V)]
        suf = [[0] * 302 for _ in range(V)]
        one = [0] * V
        ans = 1
        for x in nums:
            new = [0] * 301
            for u in range(V):
                t = abs(x - u)
                L = 0
                if one[u]:
                    L = 2
                if suf[u][t]:
                    L = max(L, suf[u][t] + 1)
                if L > new[t]:
                    new[t] = L
            for t in range(301):
                if new[t] > best[x][t]:
                    best[x][t] = new[t]
            one[x] = 1
            for d in range(300, -1, -1):
                suf[x][d] = max(best[x][d], suf[x][d + 1])
            ans = max(ans, max(new) if any(new) else 1)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 6 行：`best = [[0] * 301 for _ in range(V)]` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 28 行 `return ans` |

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
    A["读题：最长相邻绝对差递减子序列"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

