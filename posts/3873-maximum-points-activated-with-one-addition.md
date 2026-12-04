---
title: "3873. 添加一个点后可激活的最大点数"
problem_id: "3873"
slug: "maximum-points-activated-with-one-addition"
difficulty: "困难"
category: "图论"
tags: ["并查集", "数组", "哈希表"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-points-activated-with-one-addition/"
generated: "2026-12-04"
---

# 3873. 添加一个点后可激活的最大点数

> **难度**：困难　**主题**：并查集 · 数组 · 哈希表　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-points-activated-with-one-addition/)

## 一、题意与约束

给你一个二维整数数组 `points`，其中 `points[i] = [x<sub>i</sub>, y<sub>i</sub>]` 表示第 `i` 个点的坐标。`points` 中的所有坐标都 <strong>互不相同</strong>。

如果一个点被<strong>激活</strong>，那么所有与该点具有相同 <strong>x</strong> 坐标或 <strong>y</strong> 坐标的点也会被 <strong>激活</strong>。

激活会一直持续，直到没有额外的点可以被激活为止。

你可以 <strong>额外添加</strong>一个不在 `points` 数组中的整数坐标点 `(x, y)` 。从这个新添加的点开始 <strong>激活</strong>。

返回一个整数，表示可以被激活的<strong>最大</strong>点数，包括新添加的点。

<strong>示例 1：</strong>

<strong>输入：</strong> points = [[1,1],[1,2],[2,2]]

<strong>输出：</strong> 4

<strong>解释：</strong>

添加并激活一个点，例如 `(1, 3)`，会导致以下激活：

- `(1, 3)` 与 `(1, 1)` 和 `(1, 2)` 具有相同的 `x = 1`，因此 `(1, 1)` 和 `(1, 2)` 被激活。

- `(1, 2)` 与 `(2, 2)` 具有相同的 `y = 2`，因此 `(2, 2)` 被激活。

因此，被激活的点为 `(1, 3)`, `(1, 1)`, `(1, 2)`, `(2, 2)`，总计 4 个点。可以证明这是最大激活点数。

<strong>示例 2：</strong>

<strong>输入：</strong> points = [[2,2],[1,1],[3,3]]

<strong>输出：</strong> 3

<strong>解释：</strong>

添加并激活一个点，例如 `(1, 2)`，会导致以下激活：

- `(1, 2)` 与 `(1, 1)` 具有相同的 `x = 1`，因此 `(1, 1)` 被激活。

- `(1, 2)` 与 `(2, 2)` 具有相同的 `y = 2`，因此 `(2, 2)` 被激活。

因此，被激活的点为 `(1, 2)`, `(1, 1)`, `(2, 2)`，总计 3 个点。可以证明这是最大激活点数。

<strong>示例 3：</strong>

<strong>输入：</strong> points = [[2,3],[2,2],[1,1],[4,5]]

<strong>输出：</strong> 4

<strong>解释：</strong>

添加并激活一个点，例如 `(2, 1)`，会导致以下激活：

- `(2, 1)` 与 `(2, 3)` 和 `(2, 2)` 具有相同的 `x = 2`，因此 `(2, 3)` 和 `(2, 2)` 被激活。

- `(2, 1)` 与 `(1, 1)` 具有相同的 `y = 1`，因此 `(1, 1)` 被激活。

因此，被激活的点为 `(2, 1)`, `(2, 3)`, `(2, 2)`, `(1, 1)`，总计 4 个点。

<strong>提示：</strong>

- `1 <= points.length <= 10⁵`

- `points[i] = [x<sub>i</sub>, y<sub>i</sub>]`

- `-10⁹<= x<sub>i</sub>, y<sub>i</sub><= 10⁹`

- `points` 中的坐标均<strong>互不相同</strong>。

## 二、思考过程

先抓住题目的对象与目标：**添加一个点后可激活的最大点数**。它被标记为「并查集、数组、哈希表」，难度为「困难」。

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
    def maxActivated(self, points: list[list[int]]) -> int:
        n = len(points)
        xs = {}
        ys = {}
        for x, y in points:
            if x not in xs: xs[x] = len(xs)
            if y not in ys: ys[y] = len(ys)
        px = len(xs)
        parent = list(range(px + len(ys)))
        size = [0] * (px + len(ys))
        def find(a):
            while parent[a] != a:
                parent[a] = parent[parent[a]]
                a = parent[a]
            return a
        # size counts points per component via root marker later
        roots_of_points = []
        for i, (x, y) in enumerate(points):
            a = xs[x]; b = px + ys[y]
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb
        cnt = {}
        for i, (x, y) in enumerate(points):
            r = find(xs[x])
            cnt[r] = cnt.get(r, 0) + 1
        sizes = sorted(cnt.values(), reverse=True)
        if len(sizes) >= 2:
            return sizes[0] + sizes[1] + 1
        return (sizes[0] if sizes else 0) + 1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 6 行：`for x, y in points:` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 16 行 `return a`；第 30 行 `return sizes[0] + sizes[1] + 1` |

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
    A["读题：添加一个点后可激活的最大点数"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

