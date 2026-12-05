---
title: "2492. 两个城市间路径的最小分数"
problem_id: "2492"
slug: "minimum-score-of-a-path-between-two-cities"
difficulty: "中等"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "并查集", "图"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-score-of-a-path-between-two-cities/"
generated: "2026-12-05"
---

# 2492. 两个城市间路径的最小分数

> **难度**：中等　**主题**：深度优先搜索 · 广度优先搜索 · 并查集 · 图　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-score-of-a-path-between-two-cities/)

## 一、题意与约束

给你一个正整数 `n` ，表示总共有 `n` 个城市，城市从 `1` 到 `n` 编号。给你一个二维数组 `roads` ，其中 `roads[i] = [a<sub>i</sub>, b<sub>i</sub>, distance<sub>i</sub>]` 表示城市 `a<sub>i</sub>` 和 `b<sub>i</sub>` 之间有一条 <strong>双向</strong> 道路，道路距离为 `distance<sub>i</sub>` 。城市构成的图不一定是连通的。

两个城市之间一条路径的 <strong>分数</strong> 定义为这条路径中道路的 <strong>最小</strong> 距离。

返回城市 `1` 和城市 `n` 之间的所有路径的 <strong>最小</strong> 分数。

<strong>注意：</strong>

- 一条路径指的是两个城市之间的道路序列。

- 一条路径可以 <strong>多次</strong> 包含同一条道路，你也可以沿着路径多次到达城市 `1` 和城市 `n` 。

- 测试数据保证城市 `1` 和城市`n` 之间 <strong>至少</strong> 有一条路径。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/10/12/graph11.png)

```
输入：n = 4, roads = [[1,2,9],[2,3,6],[2,4,5],[1,4,7]]
输出：5
解释：城市 1 到城市 4 的路径中，分数最小的一条为：1 -> 2 -> 4 。这条路径的分数是 min(9,5) = 5 。
不存在分数更小的路径。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/10/12/graph22.png)

```
输入：n = 4, roads = [[1,2,2],[1,3,4],[3,4,7]]
输出：2
解释：城市 1 到城市 4 分数最小的路径是：1 -> 2 -> 1 -> 3 -> 4 。这条路径的分数是 min(2,2,4,7) = 2 。
```

<strong>提示：</strong>

- `2 <= n <= 10⁵`

- `1 <= roads.length <= 10⁵`

- `roads[i].length == 3`

- `1 <= a<sub>i</sub>, b<sub>i</sub><= n`

- `a<sub>i</sub>!= b<sub>i</sub>`

- `1 <= distance<sub>i</sub><= 10⁴`

- 不会有重复的边。

- 城市 `1` 和城市 `n` 之间至少有一条路径。

## 二、思考过程

先抓住题目的对象与目标：**两个城市间路径的最小分数**。它被标记为「深度优先搜索、广度优先搜索、并查集、图」，难度为「中等」。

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
    def minScore(self, n, roads):
        par=list(range(n+1))
        def find(x):
            while par[x]!=x:
                par[x]=par[par[x]]; x=par[x]
            return x
        def union(a,b):
            ra,rb=find(a),find(b)
            if ra!=rb: par[ra]=rb
        w={}
        for a,b,d in roads:
            union(a,b)
            for x,y in ((a,b),(b,a)):
                if x in w: pass
        best=10**9
        r=find(1)
        for a,b,d in roads:
            if find(a)==r: best=min(best,d)
        return best
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 5 行：`while par[x]!=x:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 7 行 `return x`；第 20 行 `return best` |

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
    A["读题：两个城市间路径的最小分数"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

