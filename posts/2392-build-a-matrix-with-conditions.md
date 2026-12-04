---
title: "2392. 给定条件下构造矩阵"
problem_id: "2392"
slug: "build-a-matrix-with-conditions"
difficulty: "困难"
category: "图论"
tags: ["图", "拓扑排序", "数组", "有向无环图", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/build-a-matrix-with-conditions/"
generated: "2026-12-04"
---

# 2392. 给定条件下构造矩阵

> **难度**：困难　**主题**：图 · 拓扑排序 · 数组 · 有向无环图 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/build-a-matrix-with-conditions/)

## 一、题意与约束

给你一个 <strong>正</strong> 整数 `k` ，同时给你：

- 一个大小为 `n` 的二维整数数组 `rowConditions` ，其中 `rowConditions[i] = [above<sub>i</sub>, below<sub>i</sub>]` 和

- 一个大小为 `m` 的二维整数数组 `colConditions` ，其中 `colConditions[i] = [left<sub>i</sub>, right<sub>i</sub>]` 。

两个数组里的整数都是 `1` 到 `k` 之间的数字。

你需要构造一个 `k x k` 的矩阵，`1` 到 `k` 每个数字需要 <strong>恰好出现一次</strong> 。剩余的数字都是<strong></strong>`0` 。

矩阵还需要满足以下条件：

- 对于所有 `0` 到 `n - 1` 之间的下标 `i` ，数字 `above<sub>i</sub>` 所在的 <strong>行</strong> 必须在数字 `below<sub>i</sub>` 所在行的上面。

- 对于所有 `0` 到 `m - 1` 之间的下标 `i` ，数字 `left<sub>i</sub>` 所在的 <strong>列</strong> 必须在数字 `right<sub>i</sub>` 所在列的左边。

返回满足上述要求的 <strong>任意</strong> 矩阵。如果不存在答案，返回一个空的矩阵。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/07/06/gridosdrawio.png)

```
输入：k = 3, rowConditions = [[1,2],[3,2]], colConditions = [[2,1],[3,2]]
输出：[[3,0,0],[0,0,1],[0,2,0]]
解释：上图为一个符合所有条件的矩阵。
行要求如下：
- 数字 1 在第 1 行，数字 2 在第 2 行，1 在 2 的上面。
- 数字 3 在第 0 行，数字 2 在第 2 行，3 在 2 的上面。
列要求如下：
- 数字 2 在第 1 列，数字 1 在第 2 列，2 在 1 的左边。
- 数字 3 在第 0 列，数字 2 在第 1 列，3 在 2 的左边。
注意，可能有多种正确的答案。
```

<strong>示例 2：</strong>

```
输入：k = 3, rowConditions = [[1,2],[2,3],[3,1],[2,3]], colConditions = [[2,1]]
输出：[]
解释：由前两个条件可以得到 3 在 1 的下面，但第三个条件是 3 在 1 的上面。
没有符合条件的矩阵存在，所以我们返回空矩阵。
```

<strong>提示：</strong>

- `2 <= k <= 400`

- `1 <= rowConditions.length, colConditions.length <= 10⁴`

- `rowConditions[i].length == colConditions[i].length == 2`

- `1 <= above<sub>i</sub>, below<sub>i</sub>, left<sub>i</sub>, right<sub>i</sub><= k`

- `above<sub>i</sub>!= below<sub>i</sub>`

- `left<sub>i</sub>!= right<sub>i</sub>`

## 二、思考过程

先抓住题目的对象与目标：**给定条件下构造矩阵**。它被标记为「图、拓扑排序、数组、有向无环图」，难度为「困难」。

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
    def buildMatrix(self, k: int, rowConditions: list[list[int]], colConditions: list[list[int]]) -> list[list[int]]:
        def topo(conds):
            indeg = [0] * (k + 1)
            adj = [[] for _ in range(k + 1)]
            for u, v in conds:
                adj[u].append(v)
                indeg[v] += 1
            order = []
            st = [v for v in range(1, k + 1) if indeg[v] == 0]
            while st:
                u = st.pop()
                order.append(u)
                for w in adj[u]:
                    indeg[w] -= 1
                    if indeg[w] == 0:
                        st.append(w)
            if len(order) != k:
                return None
            pos = [0] * (k + 1)
            for i, v in enumerate(order):
                pos[v] = i
            return pos

        rp = topo(rowConditions)
        cp = topo(colConditions)
        if rp is None or cp is None:
            return []
        mat = [[0] * k for _ in range(k)]
        for v in range(1, k + 1):
            mat[rp[v]][cp[v]] = v
        return mat

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 6 行：`adj = [[] for _ in range(k + 1)]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 20 行 `return None`；第 24 行 `return pos` |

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
    A["读题：给定条件下构造矩阵"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

