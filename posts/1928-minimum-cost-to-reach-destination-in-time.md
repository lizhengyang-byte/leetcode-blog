---
title: "1928. 规定时间内到达终点的最小花费"
problem_id: "1928"
slug: "minimum-cost-to-reach-destination-in-time"
difficulty: "困难"
category: "动态规划"
tags: ["图", "数组", "动态规划", "Dijkstra 算法"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-cost-to-reach-destination-in-time/"
generated: "2026-12-05"
---

# 1928. 规定时间内到达终点的最小花费

> **难度**：困难　**主题**：图 · 数组 · 动态规划 · Dijkstra 算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-cost-to-reach-destination-in-time/)

## 一、题意与约束

一个国家有 `n` 个城市，城市编号为 `0` 到 `n - 1` ，题目保证 <strong>所有城市</strong> 都由双向道路 <strong>连接在一起</strong> 。道路由二维整数数组 `edges` 表示，其中 `edges[i] = [x<sub>i</sub>, y<sub>i</sub>, time<sub>i</sub>]` 表示城市 `x<sub>i</sub>` 和 `y<sub>i</sub>` 之间有一条双向道路，耗费时间为 `time<sub>i</sub>` 分钟。两个城市之间可能会有多条耗费时间不同的道路，但是不会有道路两头连接着同一座城市。

每次经过一个城市时，你需要付通行费。通行费用一个长度为 `n` 且下标从 <strong>0</strong> 开始的整数数组 `passingFees` 表示，其中 `passingFees[j]` 是你经过城市 `j` 需要支付的费用。

一开始，你在城市 `0` ，你想要在 `maxTime` <strong>分钟以内</strong> （包含 `maxTime` 分钟）到达城市 `n - 1` 。旅行的 <strong>费用</strong> 为你经过的所有城市 <strong>通行费之和</strong> （<strong>包括</strong> 起点和终点城市的通行费）。

给你 `maxTime`，`edges` 和 `passingFees` ，请你返回完成旅行的 <strong>最小费用</strong> ，如果无法在 `maxTime` 分钟以内完成旅行，请你返回 `-1` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/06/04/leetgraph1-1.png)

```
输入：maxTime = 30, edges = [[0,1,10],[1,2,10],[2,5,10],[0,3,1],[3,4,10],[4,5,15]], passingFees = [5,1,2,20,20,3]
输出：11
解释：最优路径为 0 -> 1 -> 2 -> 5 ，总共需要耗费 30 分钟，需要支付 11 的通行费。
```

<strong>示例 2：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/06/04/copy-of-leetgraph1-1.png)

</strong>

```
输入：maxTime = 29, edges = [[0,1,10],[1,2,10],[2,5,10],[0,3,1],[3,4,10],[4,5,15]], passingFees = [5,1,2,20,20,3]
输出：48
解释：最优路径为 0 -> 3 -> 4 -> 5 ，总共需要耗费 26 分钟，需要支付 48 的通行费。
你不能选择路径 0 -> 1 -> 2 -> 5 ，因为这条路径耗费的时间太长。
```

<strong>示例 3：</strong>

```
输入：maxTime = 25, edges = [[0,1,10],[1,2,10],[2,5,10],[0,3,1],[3,4,10],[4,5,15]], passingFees = [5,1,2,20,20,3]
输出：-1
解释：无法在 25 分钟以内从城市 0 到达城市 5 。
```

<strong>提示：</strong>

- `1 <= maxTime <= 1000`

- `n == passingFees.length`

- `2 <= n <= 1000`

- `n - 1 <= edges.length <= 1000`

- `0 <= x<sub>i</sub>, y<sub>i</sub><= n - 1`

- `1 <= time<sub>i</sub><= 1000`

- `1 <= passingFees[j] <= 1000` 

- 图中两个节点之间可能有多条路径。

- 图中不含有自环。

## 二、思考过程

先抓住题目的对象与目标：**规定时间内到达终点的最小花费**。它被标记为「图、数组、动态规划、Dijkstra 算法」，难度为「困难」。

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
import heapq
class Solution:
    def minCost(self, maxTime, edges, passingFees):
        n=len(passingFees)
        g=[[] for _ in range(n)]
        for u,v,t in edges:
            g[u].append((v,t)); g[v].append((u,t))
        INF=10**18
        dist=[[INF]*(maxTime+1) for _ in range(n)]
        dist[0][0]=passingFees[0]
        pq=[(passingFees[0],0,0)]
        while pq:
            c,u,t=heapq.heappop(pq)
            if c>dist[u][t]: continue
            if u==n-1: return c
            for v,dt in g[u]:
                nt=t+dt
                if nt<=maxTime:
                    nc=c+passingFees[v]
                    if nc<dist[v][nt]:
                        dist[v][nt]=nc; heapq.heappush(pq,(nc,v,nt))
        return -1
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 5 行：`g=[[] for _ in range(n)]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；堆维护候选顺序 |
| 返回 | 第 15 行 `if u==n-1: return c`；第 22 行 `return -1` |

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
    A["读题：规定时间内到达终点的最小花费"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

