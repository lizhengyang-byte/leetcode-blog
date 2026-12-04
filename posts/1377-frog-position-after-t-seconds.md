---
title: "1377. T 秒后青蛙的位置"
problem_id: "1377"
slug: "frog-position-after-t-seconds"
difficulty: "困难"
category: "图论"
tags: ["树", "深度优先搜索", "广度优先搜索", "图"]
language: "Python 3"
source: "https://leetcode.cn/problems/frog-position-after-t-seconds/"
generated: "2026-12-04"
---

# 1377. T 秒后青蛙的位置

> **难度**：困难　**主题**：树 · 深度优先搜索 · 广度优先搜索 · 图　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/frog-position-after-t-seconds/)

## 一、题意与约束

给你一棵由 `n` 个顶点组成的无向树，顶点编号从 `1` 到 `n`。青蛙从 <strong>顶点 1</strong> 开始起跳。规则如下：

- 在一秒内，青蛙从它所在的当前顶点跳到另一个 <strong>未访问</strong> 过的顶点（如果它们直接相连）。

- 青蛙无法跳回已经访问过的顶点。

- 如果青蛙可以跳到多个不同顶点，那么它跳到其中任意一个顶点上的机率都相同。

- 如果青蛙不能跳到任何未访问过的顶点上，那么它每次跳跃都会停留在原地。

无向树的边用数组 `edges` 描述，其中 `edges[i] = [a<sub>i</sub>, b<sub>i</sub>]` 意味着存在一条直接连通 `a<sub>i</sub>` 和 `b<sub>i</sub>` 两个顶点的边。

返回青蛙在 <em>`t`</em> 秒后位于目标顶点 <em>`target`</em>上的概率。与实际答案相差不超过 `10⁻⁵` 的结果将被视为正确答案。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/12/21/frog1.jpg)

```
输入：n = 7, edges = [[1,2],[1,3],[1,7],[2,4],[2,6],[3,5]], t = 2, target = 4
输出：0.16666666666666666 
解释：上图显示了青蛙的跳跃路径。青蛙从顶点 1 起跳，第 1 秒 有 1/3 的概率跳到顶点 2 ，然后第 2 秒 有 1/2 的概率跳到顶点 4，因此青蛙在 2 秒后位于顶点 4 的概率是 1/3 * 1/2 = 1/6 = 0.16666666666666666 。 
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/12/21/frog2.jpg)

```
输入：n = 7, edges = [[1,2],[1,3],[1,7],[2,4],[2,6],[3,5]], t = 1, target = 7
输出：0.3333333333333333
解释：上图显示了青蛙的跳跃路径。青蛙从顶点 1 起跳，有 1/3 = 0.3333333333333333 的概率能够 1 秒 后跳到顶点 7 。 
```

<strong>提示：</strong>

- `1 <= n <= 100`

- `edges.length == n - 1`

- `edges[i].length == 2`

- `1 <= a<sub>i</sub>, b<sub>i</sub><= n`

- `1 <= t <= 50`

- `1 <= target <= n`

## 二、思考过程

先抓住题目的对象与目标：**T 秒后青蛙的位置**。它被标记为「树、深度优先搜索、广度优先搜索、图」，难度为「困难」。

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
    def frogPosition(self, n, edges, t, target):
        g = [[] for _ in range(n + 1)]
        for a, b in edges:
            g[a].append(b)
            g[b].append(a)
        def dfs(u, parent, time, prob):
            if time == t:
                return prob if u == target else 0
            children = [v for v in g[u] if v != parent]
            if not children:
                return prob if u == target else 0
            return max(dfs(v, u, time + 1, prob / len(children)) for v in children)
        if n == 1:
            return 1.0 if target == 1 else 0
        return dfs(1, 0, 0, 1.0)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 3 行：`g = [[] for _ in range(n + 1)]` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 搜索函数展开状态空间 |
| 返回 | 第 9 行 `return prob if u == target else 0`；第 12 行 `return prob if u == target else 0` |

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
    A["读题：T 秒后青蛙的位置"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

