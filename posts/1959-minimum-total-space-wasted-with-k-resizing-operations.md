---
title: "1959. K 次调整数组大小浪费的最小总空间"
problem_id: "1959"
slug: "minimum-total-space-wasted-with-k-resizing-operations"
difficulty: "中等"
category: "动态规划"
tags: ["数组", "动态规划", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-total-space-wasted-with-k-resizing-operations/"
generated: "2026-12-05"
---

# 1959. K 次调整数组大小浪费的最小总空间

> **难度**：中等　**主题**：数组 · 动态规划 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-total-space-wasted-with-k-resizing-operations/)

## 一、题意与约束

你正在设计一个动态数组。给你一个下标从 <strong>0</strong> 开始的整数数组 `nums` ，其中 `nums[i]` 是 `i` 时刻数组中的元素数目。除此以外，你还有一个整数 `k` ，表示你可以 <strong>调整</strong> 数组大小的 <strong>最多</strong> 次数（每次都可以调整成 <strong>任意</strong> 大小）。

`t` 时刻数组的大小 `size<sub>t</sub>` 必须大于等于 `nums[t]` ，因为数组需要有足够的空间容纳所有元素。`t` 时刻 <strong>浪费的空间</strong> 为 `size<sub>t</sub>- nums[t]` ，<strong>总</strong> 浪费空间为满足 `0 <= t < nums.length` 的每一个时刻 `t` 浪费的空间 <strong>之和</strong> 。

在调整数组大小不超过 `k` 次的前提下，请你返回 <strong>最小总浪费空间</strong> 。

<strong>注意：</strong>数组最开始时可以为 <strong>任意大小</strong> ，且 <strong>不计入</strong> 调整大小的操作次数。

<strong>示例 1：</strong>

```
输入：nums = [10,20], k = 0
输出：10
解释：size = [20,20].
我们可以让数组初始大小为 20 。
总浪费空间为 (20 - 10) + (20 - 20) = 10 。
```

<strong>示例 2：</strong>

```
输入：nums = [10,20,30], k = 1
输出：10
解释：size = [20,20,30].
我们可以让数组初始大小为 20 ，然后时刻 2 调整大小为 30 。
总浪费空间为 (20 - 10) + (20 - 20) + (30 - 30) = 10 。
```

<strong>示例 3：</strong>

```
输入：nums = [10,20,15,30,20], k = 2
输出：15
解释：size = [10,20,20,30,30].
我们可以让数组初始大小为 10 ，时刻 1 调整大小为 20 ，时刻 3 调整大小为 30 。
总浪费空间为 (10 - 10) + (20 - 20) + (20 - 15) + (30 - 30) + (30 - 20) = 15 。
```

<strong>提示：</strong>

- `1 <= nums.length <= 200`

- `1 <= nums[i] <= 10⁶`

- `0 <= k <= nums.length - 1`

## 二、思考过程

先抓住题目的对象与目标：**K 次调整数组大小浪费的最小总空间**。它被标记为「数组、动态规划、前缀和」，难度为「中等」。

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
    def minSpaceWastedKResizing(self, nums, k):
        n=len(nums); INF=float('inf')
        pre=[0]*(n+1)
        for i,v in enumerate(nums): pre[i+1]=pre[i]+v
        cost=[[0]*n for _ in range(n)]
        for l in range(n):
            m=0
            for r in range(l,n):
                m=max(m,nums[r]); cost[l][r]=m*(r-l+1)-(pre[r+1]-pre[l])
        K=k+1
        dp=[[INF]*(K+1) for _ in range(n+1)]
        dp[0][0]=0
        for i in range(n):
            for j in range(K+1):
                if dp[i][j]==INF: continue
                for r in range(i,n):
                    if j+1<=K:
                        v=dp[i][j]+cost[i][r]
                        if v<dp[r+1][j+1]: dp[r+1][j+1]=v
        return min(dp[n][j] for j in range(1,K+1))
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 9 处循环；首个循环在第 5 行：`for i,v in enumerate(nums): pre[i+1]=pre[i]+v` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 21 行 `return min(dp[n][j] for j in range(1,K+1))` |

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
    A["读题：K 次调整数组大小浪费的最小总空间"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

