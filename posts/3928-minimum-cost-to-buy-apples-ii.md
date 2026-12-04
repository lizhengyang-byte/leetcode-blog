---
title: "3928. 购买苹果的最低成本 II"
problem_id: "3928"
slug: "minimum-cost-to-buy-apples-ii"
difficulty: "困难"
category: "图论"
tags: ["图", "数组", "最短路", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-cost-to-buy-apples-ii/"
generated: "2026-12-04"
---

# 3928. 购买苹果的最低成本 II

> **难度**：困难　**主题**：图 · 数组 · 最短路 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-cost-to-buy-apples-ii/)

## 一、题意与约束

给你一个整数 `n` 和一个长度为 `n` 的整数数组 `prices`，其中 `prices[i]` 表示商店 `i` 中苹果的价格。

另给定一个二维整数数组 `roads`，其中 `roads[i] = [u<sub>i</sub>, v<sub>i</sub>, cost<sub>i</sub>, tax<sub>i</sub>]` 表示一条<strong>双向</strong>道路：

- `u<sub>i</sub>` 和 `v<sub>i</sub>` 是该道路连接的两个商店。

- `cost<sub>i</sub>` 表示在 <strong>不携带苹果</strong>时通过该道路的花费。

- `tax<sub>i</sub>` 表示在 <strong>携带苹果</strong> 时，该道路费用相对于 `cost<sub>i</sub>` 的乘数。

对于每个商店 `i`，你可以选择其中之一：

- 直接在商店 `i` 购买苹果，花费为 `prices[i]`。

- 以<strong>空手</strong>状态，通过 <strong>任意数量</strong>的道路前往任意一家商店 `j`，以 `prices[j]` 的价格购买苹果，然后携带苹果返回商店 `i`。返回途中，每条道路的费用为 `cost * tax`。

前往商店时（空手）和返回时（携带苹果）所经过的路径可以<strong>不同</strong>。

返回一个长度为 `n` 的整数数组 `ans`，其中 `ans[i]` 表示从商店 `i` 出发购买到苹果所需的 <strong>最小</strong>总花费。

<strong>示例 1：</strong>

<strong>输入：</strong> n = 2, prices = [8,3], roads = [[0,1,1,2]]

<strong>输出：</strong> [6,3]

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/08/22/screenshot-2025-08-23-at-23341-am.png)

| 商店 i | prices[i] | 商店 j | prices[j] | cost i | tax i | 去程花费 | 返程花费 | 总花费 | 最小值 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 8 | 1 | 3 | 1 | 2 | 1 | 1 * 2 = 2 | 1 + 2 + 3 = 6 | min(8, 6) = 6 |
| 1 | 3 | 0 | 8 | 1 | 2 | 1 | 1 * 2 = 2 | 1 + 2 + 8 = 11 | min(3, 11) = 3 |

因此，答案为 `[6, 3]`。

<strong>示例 2：</strong>

<strong>输入：</strong> n = 3, prices = [9,4,6], roads = [[0,1,1,3],[1,2,4,2]]

<strong>输出：</strong> [8,4,6]

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/08/22/screenshot-2025-08-23-at-23736-am.png)

| 商店 i | prices[i] | 商店 j | prices[j] | cost i | tax i | 去程花费 | 返程花费 | 总花费 | 最小值 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 9 | 1 | 4 | 1 | 3 | 1 | 1 * 3 = 3 | 1 + 3 + 4 = 8 | min(9, 8) = 8 |
| 1 | 4 | 2 | 6 | 4 | 2 | 4 | 4 * 2 = 8 | 4 + 8 + 6 = 18 | min(4, 18) = 4 |
| 2 | 6 | 1 | 4 | 4 | 2 | 4 | 4 * 2 = 8 | 4 + 8 + 4 = 16 | min(6, 16) = 6 |

因此，答案为 `[8, 4, 6]`。

<strong>示例 3：</strong>

<strong>输入：</strong> n = 3, prices = [10,11,1], roads = [[0,2,1,3],[1,2,3,4],[0,1,5,2]]

<strong>输出：</strong> [5,11,1]

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/08/22/screenshot-2025-08-23-at-24644-am.png)

| 商店 i | prices[i] | 商店 j | prices[j] | cost i | tax i | 去程花费 | 返程花费 | 总花费 | 最小值 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 10 | 2 | 1 | 1 | 3 | 1 | 1 * 3 = 3 | 1 + 3 + 1 = 5 | min(10, 5) = 5 |
| 1 | 11 | 2 | 1 | 3 | 4 | 3 | 3 * 4 = 12 | 3 + 12 + 1 = 16 | min(11, 16) = 11 |
| 2 | 1 | 0 | 10 | 1 | 3 | 1 | 1 * 3 = 3 | 1 + 3 + 10 = 14 | min(1, 14) = 1 |

因此，答案为 `[5, 11, 1]`。

<strong>提示：</strong>

- `1 <= n <= 1000`

- `prices.length == n`

- `1 <= prices[i] <= 10⁹`

- `0 <= roads.length <= min(n × (n - 1) / 2, 2000)`

- `roads[i] = [u<sub>i</sub>, v<sub>i</sub>, cost<sub>i</sub>, tax<sub>i</sub>]`

- `0 <= u<sub>i</sub>, v<sub>i</sub><= n - 1`

- `u<sub>i</sub>!= v<sub>i</sub>`

- `1 <= cost<sub>i</sub><= 10⁹`

- `1 <= tax<sub>i</sub><= 100`

- 不存在重复边。

## 二、思考过程

先抓住题目的对象与目标：**购买苹果的最低成本 II**。它被标记为「图、数组、最短路、堆」，难度为「困难」。

第一层思考：把元素间关系写成边，问题就从“枚举组合”转为“在图上传播信息”。先确认是有向/无向、带权/无权，再选择遍历、最短路或连通性工具。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **图论**。形式化建模如下：

图 $G=(V,E)$，边权 $w:E\to\mathbb{R}$。BFS 按层扩展，满足
$$dist[v]=dist[u]+1,\quad (u,v)\in E,$$
得到无权图最短路；带权非负边使用 Dijkstra 的松弛
$$dist[v]=\min(dist[v],dist[u]+w(u,v)).$$
连通分量则等价于顶点集上的等价关系。

![图论结构示意图](../assets/diagrams/graph.svg)

*图：图模型：顶点是对象，边是关系或代价。*

## 四、算法设计

1. 建图并确定边权
2. 选择 BFS/DFS/最短路
3. 维护距离或访问标记
4. 汇总连通块或目标点

## 五、代码实现

```python3
from typing import List
import heapq
class Solution:
    def minCost(self, n: int, prices: List[int], roads: List[List[int]]) -> List[int]:
        g=[[] for _ in range(n)]
        for u,v,c,t in roads:
            g[u].append((v,c,c*t));g[v].append((u,c,c*t))
        ans=[]
        INF=10**30
        for s in range(n):
            d1=[INF]*n;d1[s]=0;h=[(0,s)]
            while h:
                d,u=heapq.heappop(h)
                if d!=d1[u]:continue
                for v,c,ct in g[u]:
                    nd=d+c
                    if nd<d1[v]:d1[v]=nd;heapq.heappush(h,(nd,v))
            d2=[INF]*n;d2[s]=0;h=[(0,s)]
            while h:
                d,u=heapq.heappop(h)
                if d!=d2[u]:continue
                for v,c,ct in g[u]:
                    nd=d+ct
                    if nd<d2[v]:d2[v]=nd;heapq.heappush(h,(nd,v))
            best=prices[s]
            for j in range(n):
                v=prices[j]+d1[j]+d2[j]
                if v<best:best=v
            ans.append(best)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 5 行：`g=[[] for _ in range(n)]` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 堆维护候选顺序 |
| 返回 | 第 30 行 `return ans` |

代码的骨架是“维护 图论 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

BFS 按距离分层，首次到达即最短；Dijkstra 每次取出当前最小未确定点，非负边保证其距离不再被改进。

## 八、复杂度分析

- **时间**：O(|V| + |E|)（BFS/DFS）或 O(|E| log |V|)（最短路）
- **空间**：O(|V| + |E|)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 重边与自环
- 节点编号 0/1 基准
- 非连通图

## 十、算法地图

```mermaid
flowchart LR
    A["读题：购买苹果的最低成本 II"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

