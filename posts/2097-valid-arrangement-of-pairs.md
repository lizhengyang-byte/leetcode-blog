---
title: "2097. 合法重新排列数对"
problem_id: "2097"
slug: "valid-arrangement-of-pairs"
difficulty: "困难"
category: "图论"
tags: ["深度优先搜索", "图", "数组", "欧拉路径", "欧拉回路", "半欧拉图"]
language: "Python 3"
source: "https://leetcode.cn/problems/valid-arrangement-of-pairs/"
generated: "2026-12-05"
---

# 2097. 合法重新排列数对

> **难度**：困难　**主题**：深度优先搜索 · 图 · 数组 · 欧拉路径 · 欧拉回路 · 半欧拉图　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/valid-arrangement-of-pairs/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始的二维整数数组 `pairs` ，其中 `pairs[i] = [start<sub>i</sub>, end<sub>i</sub>]` 。如果 `pairs` 的一个重新排列，满足对每一个下标 `i` （ `1 <= i < pairs.length` ）都有 `end<sub>i-1</sub>== start<sub>i</sub>`<sub></sub>，那么我们就认为这个重新排列是 `pairs` 的一个 <strong>合法重新排列</strong> 。

请你返回 <strong>任意一个</strong> `pairs` 的合法重新排列。

<strong>注意：</strong>数据保证至少存在一个 `pairs` 的合法重新排列。

<strong>示例 1：</strong>

```
输入：pairs = [[5,1],[4,5],[11,9],[9,4]]
输出：[[11,9],[9,4],[4,5],[5,1]]
解释：
输出的是一个合法重新排列，因为每一个 endi-1 都等于 starti 。
end0 = 9 == 9 = start1 
end1 = 4 == 4 = start2
end2 = 5 == 5 = start3
```

<strong>示例 2：</strong>

```
输入：pairs = [[1,3],[3,2],[2,1]]
输出：[[1,3],[3,2],[2,1]]
解释：
输出的是一个合法重新排列，因为每一个 endi-1 都等于 starti 。
end0 = 3 == 3 = start1
end1 = 2 == 2 = start2
重新排列后的数组 [[2,1],[1,3],[3,2]] 和 [[3,2],[2,1],[1,3]] 都是合法的。
```

<strong>示例 3：</strong>

```
输入：pairs = [[1,2],[1,3],[2,1]]
输出：[[1,2],[2,1],[1,3]]
解释：
输出的是一个合法重新排列，因为每一个 endi-1 都等于 starti 。
end0 = 2 == 2 = start1
end1 = 1 == 1 = start2
```

<strong>提示：</strong>

- `1 <= pairs.length <= 10⁵`

- `pairs[i].length == 2`

- `0 <= start<sub>i</sub>, end<sub>i</sub><= 10⁹`

- `start<sub>i</sub>!= end<sub>i</sub>`

- `pairs` 中不存在一模一样的数对。

- 至少 <strong>存在</strong> 一个合法的 `pairs` 重新排列。

## 二、思考过程

先抓住题目的对象与目标：**合法重新排列数对**。它被标记为「深度优先搜索、图、数组、欧拉路径」，难度为「困难」。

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
from collections import defaultdict, deque

class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        adj = defaultdict(deque)
        indeg = defaultdict(int)
        outdeg = defaultdict(int)
        nodes = set()
        for u, v in pairs:
            adj[u].append(v)
            outdeg[u] += 1
            indeg[v] += 1
            nodes.add(u); nodes.add(v)
        start = pairs[0][0]
        for node in nodes:
            if outdeg[node] - indeg[node] == 1:
                start = node
                break
        stack = [start]
        route = []
        while stack:
            u = stack[-1]
            if adj[u]:
                v = adj[u].popleft()
                stack.append(v)
            else:
                route.append(stack.pop())
        route.reverse()
        return [[route[i], route[i + 1]] for i in range(len(route) - 1)]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 5 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 11 行：`for u, v in pairs:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；队列控制搜索顺序；栈保存待处理状态 |
| 返回 | 第 31 行 `return [[route[i], route[i + 1]] for i in range(len(route) - 1)]` |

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
    A["读题：合法重新排列数对"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

