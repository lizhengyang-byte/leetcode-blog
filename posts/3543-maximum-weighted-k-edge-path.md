---
title: "3543. K 条边路径的最大边权和"
problem_id: "3543"
slug: "maximum-weighted-k-edge-path"
difficulty: "中等"
category: "动态规划"
tags: ["图", "哈希表", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-weighted-k-edge-path/"
generated: "2026-12-05"
---

# 3543. K 条边路径的最大边权和

> **难度**：中等　**主题**：图 · 哈希表 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-weighted-k-edge-path/)

## 一、题意与约束

给你一个整数 `n` 和一个包含 `n` 个节点（编号从 0 到 `n - 1`）的 <strong>有向无环图（DAG）</strong>。该图由二维数组 `edges` 表示，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, w<sub>i</sub>]` 表示一条从节点 `u<sub>i</sub>` 到 `v<sub>i</sub>` 的有向边，边的权值为 `w<sub>i</sub>`。

同时给你两个整数 `k` 和 `t`。

你的任务是确定在图中边权和 <strong>尽可能大的</strong>路径，该路径需满足以下两个条件：

- 路径包含 <strong>恰好</strong> `k` 条边；

- 路径上的边权值之和 <strong>严格小于</strong> `t`。

返回满足条件的一个路径的 <strong>最大</strong>边权和。如果不存在这样的路径，则返回 `-1`。

<strong>示例 1：</strong>

<strong>输入:</strong> n = 3, edges = [[0,1,1],[1,2,2]], k = 2, t = 4

<strong>输出:</strong> 3

<strong>解释:</strong>

![题面示意图](https://pic.leetcode.cn/1746838989-LicEZO-screenshot-2025-04-10-at-061326.png)

- 唯一包含 `k = 2` 条边的路径是 `0 -> 1 -> 2`，其权重和为 `1 + 2 = 3 < t`。

- 因此，最大可能的边权和为 3。

<strong>示例 2：</strong>

<strong>输入:</strong> n = 3, edges = [[0,1,2],[0,2,3]], k = 1, t = 3

<strong>输出:</strong> 2

<strong>解释:</strong>

![题面示意图](https://pic.leetcode.cn/1746838989-dlWmbI-screenshot-2025-04-10-at-061406.png)

- 存在两个包含 `k = 1` 条边的路径：

- `0 -> 1`，权重为 `2 < t`。

- `0 -> 2`，权重为 `3 = t`，不满足小于 `t` 的条件。

- 因此，最大可能的边权和为 2。

<strong>示例 3：</strong>

<strong>输入:</strong> n = 3, edges = [[0,1,6],[1,2,8]], k = 1, t = 6

<strong>输出:</strong> -1

<strong>解释:</strong>

![题面示意图](https://pic.leetcode.cn/1746838989-fIoKEG-screenshot-2025-04-10-at-061442.png)

- 存在两个包含 `k = 1` 条边的路径：

- `0 -> 1`，权重为 `6 = t`，不满足严格小于 `t`。

- `1 -> 2`，权重为 `8 > t`。

- 由于没有满足条件的路径，答案为 -1。

<strong>提示:</strong>

- `1 <= n <= 300`

- `0 <= edges.length <= 300`

- `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, w<sub>i</sub>]`

- `0 <= u<sub>i</sub>, v<sub>i</sub>< n`

- `u<sub>i</sub>!= v<sub>i</sub>`

- `1 <= w<sub>i</sub><= 10`

- `0 <= k <= 300`

- `1 <= t <= 600`

- 输入图是 <strong>有向无环图（DAG）</strong>。

- 不存在重复的边。

## 二、思考过程

先抓住题目的对象与目标：**K 条边路径的最大边权和**。它被标记为「图、哈希表、动态规划」，难度为「中等」。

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
    def maxWeight(self, n: int, edges: List[List[int]], k: int, t: int) -> int:
        dp = [[set() for _ in range(k + 1)] for _ in range(n)]
        for u in range(n):
            dp[u][0].add(0)
        for e in range(k):
            for u, v, w in edges:
                for s in dp[u][e]:
                    ns = s + w
                    if ns < t:
                        dp[v][e + 1].add(ns)
        ans = -1
        for u in range(n):
            if dp[u][k]:
                ans = max(ans, max(dp[u][k]))
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 5 行：`dp = [[set() for _ in range(k + 1)] for _ in range(n)]` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引 |
| 返回 | 第 18 行 `return ans` |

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
    A["读题：K 条边路径的最大边权和"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

