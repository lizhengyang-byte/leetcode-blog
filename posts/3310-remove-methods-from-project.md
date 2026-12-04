---
title: "3310. 移除可疑的方法"
problem_id: "3310"
slug: "remove-methods-from-project"
difficulty: "中等"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "图"]
language: "Python 3"
source: "https://leetcode.cn/problems/remove-methods-from-project/"
generated: "2026-12-04"
---

# 3310. 移除可疑的方法

> **难度**：中等　**主题**：深度优先搜索 · 广度优先搜索 · 图　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/remove-methods-from-project/)

## 一、题意与约束

你正在维护一个项目，该项目有 `n` 个方法，编号从 `0` 到 `n - 1`。

给你两个整数 `n` 和 `k`，以及一个二维整数数组 `invocations`，其中 `invocations[i] = [a<sub>i</sub>, b<sub>i</sub>]` 表示方法 `a<sub>i</sub>` 调用了方法 `b<sub>i</sub>`。

已知如果方法 `k` 存在一个已知的 bug。那么方法 `k` 以及它直接或间接调用的任何方法都被视为<strong></strong><strong>可疑方法</strong> ，我们需要从项目中移除这些方法。

只有当一组方法没有被这组之外的任何方法调用时，这组方法才能被移除。

返回一个数组，包含移除所有<strong></strong><strong>可疑方法</strong> 后剩下的所有方法。你可以以任意顺序返回答案。如果无法移除<strong>所有</strong>可疑方法，则<strong>不</strong>移除任何方法。

<strong>示例 1:</strong>

<strong>输入:</strong> n = 4, k = 1, invocations = [[1,2],[0,1],[3,2]]

<strong>输出:</strong> [0,1,2,3]

<strong>解释:</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/07/18/graph-2.png)

方法 2 和方法 1 是可疑方法，但它们分别直接被方法 3 和方法 0 调用。由于方法 3 和方法 0 不是可疑方法，我们无法移除任何方法，故返回所有方法。

<strong>示例 2:</strong>

<strong>输入:</strong> n = 5, k = 0, invocations = [[1,2],[0,2],[0,1],[3,4]]

<strong>输出:</strong> [3,4]

<strong>解释:</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/07/18/graph-3.png)

方法 0、方法 1 和方法 2 是可疑方法，且没有被任何其他方法直接调用。我们可以移除它们。

<strong>示例 3:</strong>

<strong>输入:</strong> n = 3, k = 2, invocations = [[1,2],[0,1],[2,0]]

<strong>输出:</strong> []

<strong>解释:</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/07/20/graph.png)

所有方法都是可疑方法。我们可以移除它们。

<strong>提示:</strong>

- `1 <= n <= 10⁵`

- `0 <= k <= n - 1`

- `0 <= invocations.length <= 2 * 10⁵`

- `invocations[i] == [a<sub>i</sub>, b<sub>i</sub>]`

- `0 <= a<sub>i</sub>, b<sub>i</sub><= n - 1`

- `a<sub>i</sub>!= b<sub>i</sub>`

- `invocations[i] != invocations[j]`

## 二、思考过程

先抓住题目的对象与目标：**移除可疑的方法**。它被标记为「深度优先搜索、广度优先搜索、图」，难度为「中等」。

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
from collections import deque
from typing import List

class Solution:
    def remainingMethods(self, n: int, k: int, invocations: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(n)]
        for a, b in invocations:
            adj[a].append(b)
        seen = [False] * n
        dq = deque([k])
        seen[k] = True
        while dq:
            u = dq.popleft()
            for v in adj[u]:
                if not seen[v]:
                    seen[v] = True
                    dq.append(v)
        susp = set(i for i in range(n) if seen[i])
        for a, b in invocations:
            if b in susp and a not in susp:
                return list(range(n))
        return [i for i in range(n) if i not in susp]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 6 行：`adj = [[] for _ in range(n)]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 21 行 `return list(range(n))`；第 22 行 `return [i for i in range(n) if i not in susp]` |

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
    A["读题：移除可疑的方法"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

