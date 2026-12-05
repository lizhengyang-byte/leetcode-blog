---
title: "1937. 扣分后的最大得分"
problem_id: "1937"
slug: "maximum-number-of-points-with-cost"
difficulty: "中等"
category: "动态规划"
tags: ["数组", "动态规划", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-number-of-points-with-cost/"
generated: "2026-12-05"
---

# 1937. 扣分后的最大得分

> **难度**：中等　**主题**：数组 · 动态规划 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-number-of-points-with-cost/)

## 一、题意与约束

给你一个 `m x n` 的整数矩阵 `points` （下标从 <strong>0</strong> 开始）。一开始你的得分为 `0` ，你想最大化从矩阵中得到的分数。

你的得分方式为：<strong>每一行</strong> 中选取一个格子，选中坐标为 `(r, c)` 的格子会给你的总得分 <strong>增加</strong> `points[r][c]` 。

然而，相邻行之间被选中的格子如果隔得太远，你会失去一些得分。对于相邻行 `r` 和 `r + 1` （其中 `0 <= r < m - 1`），选中坐标为 `(r, c<sub>1</sub>)` 和 `(r + 1, c<sub>2</sub>)` 的格子，你的总得分 <strong>减少</strong> `abs(c<sub>1</sub>- c<sub>2</sub>)` 。

请你返回你能得到的 <strong>最大</strong> 得分。

`abs(x)` 定义为：

- 如果 `x >= 0` ，那么值为 `x` 。

- 如果 `x < 0` ，那么值为 `-x` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/07/12/screenshot-2021-07-12-at-13-40-26-diagram-drawio-diagrams-net.png)

```
输入：points = [[1,2,3],[1,5,1],[3,1,1]]
输出：9
解释：
蓝色格子是最优方案选中的格子，坐标分别为 (0, 2)，(1, 1) 和 (2, 0) 。
你的总得分增加 3 + 5 + 3 = 11 。
但是你的总得分需要扣除 abs(2 - 1) + abs(1 - 0) = 2 。
你的最终得分为 11 - 2 = 9 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/07/12/screenshot-2021-07-12-at-13-42-14-diagram-drawio-diagrams-net.png)

```
输入：points = [[1,5],[2,3],[4,2]]
输出：11
解释：
蓝色格子是最优方案选中的格子，坐标分别为 (0, 1)，(1, 1) 和 (2, 0) 。
你的总得分增加 5 + 3 + 4 = 12 。
但是你的总得分需要扣除 abs(1 - 1) + abs(1 - 0) = 1 。
你的最终得分为 12 - 1 = 11 。
```

<strong>提示：</strong>

- `m == points.length`

- `n == points[r].length`

- `1 <= m, n <= 10⁵`

- `1 <= m * n <= 10⁵`

- `0 <= points[r][c] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**扣分后的最大得分**。它被标记为「数组、动态规划、矩阵」，难度为「中等」。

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
    def maxPoints(self, points):
        m=len(points); n=len(points[0])
        dp=points[0][:]; K=10**18
        for i in range(1,m):
            left=[0]*n; right=[0]*n
            left[0]=dp[0]
            for j in range(1,n): left[j]=max(left[j-1]-1,dp[j])
            right[n-1]=dp[n-1]
            for j in range(n-2,-1,-1): right[j]=max(right[j+1]-1,dp[j])
            dp=[max(left[j],right[j])+points[i][j] for j in range(n)]
        return max(dp)
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 5 行：`for i in range(1,m):` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 12 行 `return max(dp)` |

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
    A["读题：扣分后的最大得分"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

