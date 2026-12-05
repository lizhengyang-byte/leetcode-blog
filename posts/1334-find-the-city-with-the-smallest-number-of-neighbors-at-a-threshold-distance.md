---
title: "1334. 阈值距离内邻居最少的城市"
problem_id: "1334"
slug: "find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance"
difficulty: "中等"
category: "动态规划"
tags: ["图", "动态规划", "最短路", "Dijkstra 算法", "Floyd 算法", "Bellman–Ford 算法"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance/"
generated: "2026-12-05"
---

# 1334. 阈值距离内邻居最少的城市

> **难度**：中等　**主题**：图 · 动态规划 · 最短路 · Dijkstra 算法 · Floyd 算法 · Bellman–Ford 算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance/)

## 一、题意与约束

有 `n` 个城市，按从 `0` 到 `n-1` 编号。给你一个边数组 `edges`，其中 `edges[i] = [from<sub>i</sub>, to<sub>i</sub>, weight<sub>i</sub>]` 代表 `from<sub>i</sub>` 和 `to<sub>i</sub>`<sub></sub>两个城市之间的双向加权边，距离阈值是一个整数 `distanceThreshold`。

返回在路径距离限制为 `distanceThreshold` 以内可到达城市最少的城市。如果有多个这样的城市，则返回编号最大的城市。

注意，连接城市 <em><strong>i</strong></em> 和 <em><strong>j</strong></em> 的路径的距离等于沿该路径的所有边的权重之和。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/08/23/problem1334example1.png)

```
输入：n = 4, edges = [[0,1,3],[1,2,1],[1,3,4],[2,3,1]], distanceThreshold = 4
输出：3
解释：城市分布图如上。
每个城市阈值距离 distanceThreshold = 4 内的邻居城市分别是：
城市 0 -> [城市 1, 城市 2] 
城市 1 -> [城市 0, 城市 2, 城市 3] 
城市 2 -> [城市 0, 城市 1, 城市 3] 
城市 3 -> [城市 1, 城市 2] 
城市 0 和 3 在阈值距离 4 以内都有 2 个邻居城市，但是我们必须返回城市 3，因为它的编号最大。
```

<strong>示例 2：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/08/23/problem1334example0.png)

</strong>

```
输入：n = 5, edges = [[0,1,2],[0,4,8],[1,2,3],[1,4,2],[2,3,1],[3,4,1]], distanceThreshold = 2
输出：0
解释：城市分布图如上。 
每个城市阈值距离 distanceThreshold = 2 内的邻居城市分别是：
城市 0 -> [城市 1] 
城市 1 -> [城市 0, 城市 4] 
城市 2 -> [城市 3, 城市 4] 
城市 3 -> [城市 2, 城市 4]
城市 4 -> [城市 1, 城市 2, 城市 3] 
城市 0 在阈值距离 2 以内只有 1 个邻居城市。
```

<strong>提示：</strong>

- `2 <= n <= 100`

- `1 <= edges.length <= n * (n - 1) / 2`

- `edges[i].length == 3`

- `0 <= from<sub>i</sub>< to<sub>i</sub>< n`

- `1 <= weight<sub>i</sub>, distanceThreshold <= 10^4`

- 所有 `(from<sub>i</sub>, to<sub>i</sub>)` 都是不同的。

## 二、思考过程

先抓住题目的对象与目标：**阈值距离内邻居最少的城市**。它被标记为「图、动态规划、最短路、Dijkstra 算法」，难度为「中等」。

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
    def findTheCity(self, n, edges, distanceThreshold):
        INF = float('inf')
        d = [[INF] * n for _ in range(n)]
        for i in range(n):
            d[i][i] = 0
        for a, b, w in edges:
            d[a][b] = min(d[a][b], w)
            d[b][a] = min(d[b][a], w)
        for k in range(n):
            for i in range(n):
                dik = d[i][k]
                if dik == INF:
                    continue
                row = d[i]
                dk = d[k]
                for j in range(n):
                    if dik + dk[j] < row[j]:
                        row[j] = dik + dk[j]
        best_cnt = None
        best_city = -1
        for i in range(n):
            cnt = sum(1 for j in range(n) if j != i and d[i][j] <= distanceThreshold)
            if best_cnt is None or cnt <= best_cnt:
                best_cnt = cnt
                best_city = i
        return best_city

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 4 行：`d = [[INF] * n for _ in range(n)]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 27 行 `return best_city` |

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
    A["读题：阈值距离内邻居最少的城市"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

