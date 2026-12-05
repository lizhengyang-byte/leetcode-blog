---
title: "2065. 最大化一张图中的路径价值"
problem_id: "2065"
slug: "maximum-path-quality-of-a-graph"
difficulty: "困难"
category: "图论"
tags: ["图", "数组", "回溯"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-path-quality-of-a-graph/"
generated: "2026-12-05"
---

# 2065. 最大化一张图中的路径价值

> **难度**：困难　**主题**：图 · 数组 · 回溯　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-path-quality-of-a-graph/)

## 一、题意与约束

给你一张 <strong>无向</strong> 图，图中有 `n` 个节点，节点编号从 `0` 到 `n - 1` （<strong>都包括</strong>）。同时给你一个下标从 <strong>0</strong> 开始的整数数组 `values` ，其中 `values[i]` 是第 `i` 个节点的 <strong>价值</strong> 。同时给你一个下标从 <strong>0</strong> 开始的二维整数数组 `edges` ，其中 `edges[j] = [u<sub>j</sub>, v<sub>j</sub>, time<sub>j</sub>]` 表示节点 `u<sub>j</sub>` 和 `v<sub>j</sub>` 之间有一条需要 `time<sub>j</sub>` 秒才能通过的无向边。最后，给你一个整数 `maxTime` 。

<strong>合法路径</strong> 指的是图中任意一条从节点 `0` 开始，最终回到节点 `0` ，且花费的总时间 <strong>不超过</strong> `maxTime` 秒的一条路径。你可以访问一个节点任意次。一条合法路径的 <strong>价值</strong> 定义为路径中 <strong>不同节点</strong> 的价值 <strong>之和</strong> （每个节点的价值 <strong>至多</strong> 算入价值总和中一次）。

请你返回一条合法路径的 <strong>最大</strong> 价值。

<strong>注意：</strong>每个节点 <strong>至多</strong> 有 <strong>四条</strong> 边与之相连。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/10/19/ex1drawio.png)

```
输入：values = [0,32,10,43], edges = [[0,1,10],[1,2,15],[0,3,10]], maxTime = 49
输出：75
解释：
一条可能的路径为：0 -> 1 -> 0 -> 3 -> 0 。总花费时间为 10 + 10 + 10 + 10 = 40 <= 49 。
访问过的节点为 0 ，1 和 3 ，最大路径价值为 0 + 32 + 43 = 75 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/10/19/ex2drawio.png)

```
输入：values = [5,10,15,20], edges = [[0,1,10],[1,2,10],[0,3,10]], maxTime = 30
输出：25
解释：
一条可能的路径为：0 -> 3 -> 0 。总花费时间为 10 + 10 = 20 <= 30 。
访问过的节点为 0 和 3 ，最大路径价值为 5 + 20 = 25 。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/10/19/ex31drawio.png)

```
输入：values = [1,2,3,4], edges = [[0,1,10],[1,2,11],[2,3,12],[1,3,13]], maxTime = 50
输出：7
解释：
一条可能的路径为：0 -> 1 -> 3 -> 1 -> 0 。总花费时间为 10 + 13 + 13 + 10 = 46 <= 50 。
访问过的节点为 0 ，1 和 3 ，最大路径价值为 1 + 2 + 4 = 7 。
```

<strong>示例 4：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/10/21/ex4drawio.png)

</strong>

```
输入：values = [0,1,2], edges = [[1,2,10]], maxTime = 10
输出：0
解释：
唯一一条路径为 0 。总花费时间为 0 。
唯一访问过的节点为 0 ，最大路径价值为 0 。
```

<strong>提示：</strong>

- `n == values.length`

- `1 <= n <= 1000`

- `0 <= values[i] <= 10⁸`

- `0 <= edges.length <= 2000`

- `edges[j].length == 3`

- `0 <= u<sub>j</sub>< v<sub>j</sub><= n - 1`

- `10 <= time<sub>j</sub>, maxTime <= 100`

- `[u<sub>j</sub>, v<sub>j</sub>]` 所有节点对 <strong>互不相同</strong> 。

- 每个节点 <strong>至多有四条</strong>边。

- 图可能不连通。

## 二、思考过程

先抓住题目的对象与目标：**最大化一张图中的路径价值**。它被标记为「图、数组、回溯」，难度为「困难」。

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
class Solution:
    def maximalPathQuality(self, values, edges, maxTime):
        from collections import defaultdict
        g=defaultdict(list)
        for u,v,t in edges:
            g[u].append((v,t)); g[v].append((u,t))
        best=0
        def dfs(u,time,seen):
            nonlocal best
            if time>maxTime: return
            seen=seen|{u}
            val=sum(values[i] for i in seen)
            if u==0: best=max(best,val)
            for v,t in g[u]:
                if time+t<=maxTime: dfs(v,time+t,seen)
        dfs(0,0,set())
        return best
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 5 行：`for u,v,t in edges:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；搜索函数展开状态空间 |
| 返回 | 第 10 行 `if time>maxTime: return`；第 17 行 `return best` |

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
    A["读题：最大化一张图中的路径价值"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

