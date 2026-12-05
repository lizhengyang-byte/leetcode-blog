---
title: "332. 重新安排行程"
problem_id: "332"
slug: "reconstruct-itinerary"
difficulty: "困难"
category: "图论"
tags: ["深度优先搜索", "图", "数组", "字符串", "排序", "欧拉路径", "欧拉回路", "堆", "半欧拉图"]
language: "Python 3"
source: "https://leetcode.cn/problems/reconstruct-itinerary/"
generated: "2026-12-05"
---

# 332. 重新安排行程

> **难度**：困难　**主题**：深度优先搜索 · 图 · 数组 · 字符串 · 排序 · 欧拉路径 · 欧拉回路 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/reconstruct-itinerary/)

## 一、题意与约束

给你一份航线列表 `tickets` ，其中 `tickets[i] = [from<sub>i</sub>, to<sub>i</sub>]` 表示飞机出发和降落的机场地点。请你对该行程进行重新规划排序。

所有这些机票都属于一个从 `JFK`（肯尼迪国际机场）出发的先生，所以该行程必须从 `JFK` 开始。如果存在多种有效的行程，请你按字典排序返回最小的行程组合。

- 例如，行程 `["JFK", "LGA"]` 与 `["JFK", "LGB"]` 相比就更小，排序更靠前。

假定所有机票至少存在一种合理的行程。且所有的机票 必须都用一次 且 只能用一次。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/03/14/itinerary1-graph.jpg)

```
输入：tickets = [["MUC","LHR"],["JFK","MUC"],["SFO","SJC"],["LHR","SFO"]]
输出：["JFK","MUC","LHR","SFO","SJC"]
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/03/14/itinerary2-graph.jpg)

```
输入：tickets = [["JFK","SFO"],["JFK","ATL"],["SFO","ATL"],["ATL","JFK"],["ATL","SFO"]]
输出：["JFK","ATL","JFK","SFO","ATL","SFO"]
解释：另一种有效的行程是 ["JFK","SFO","ATL","JFK","ATL","SFO"] ，但是它字典排序更大更靠后。
```

<strong>提示：</strong>

- `1 <= tickets.length <= 300`

- `tickets[i].length == 2`

- `from<sub>i</sub>.length == 3`

- `to<sub>i</sub>.length == 3`

- `from<sub>i</sub>` 和 `to<sub>i</sub>` 由大写英文字母组成

- `from<sub>i</sub>!= to<sub>i</sub>`

## 二、思考过程

先抓住题目的对象与目标：**重新安排行程**。它被标记为「深度优先搜索、图、数组、字符串」，难度为「困难」。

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
import heapq

class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        graph = {}
        for a, b in tickets:
            graph.setdefault(a, []).append(b)
        for k in graph:
            heapq.heapify(graph[k])
        route = []
        stack = ['JFK']
        while stack:
            node = stack[-1]
            if graph.get(node):
                stack.append(heapq.heappop(graph[node]))
            else:
                route.append(stack.pop())
        return route[::-1]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 6 行：`for a, b in tickets:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；堆维护候选顺序；栈保存待处理状态 |
| 返回 | 第 18 行 `return route[::-1]` |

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
    A["读题：重新安排行程"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

