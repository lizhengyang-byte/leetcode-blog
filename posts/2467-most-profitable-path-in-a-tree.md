---
title: "2467. 树上最大得分和路径"
problem_id: "2467"
slug: "most-profitable-path-in-a-tree"
difficulty: "中等"
category: "图论"
tags: ["树", "深度优先搜索", "广度优先搜索", "图", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/most-profitable-path-in-a-tree/"
generated: "2026-12-05"
---

# 2467. 树上最大得分和路径

> **难度**：中等　**主题**：树 · 深度优先搜索 · 广度优先搜索 · 图 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/most-profitable-path-in-a-tree/)

## 一、题意与约束

一个 `n` 个节点的无向树，节点编号为 `0` 到 `n - 1` ，树的根结点是 `0` 号节点。给你一个长度为 `n - 1` 的二维整数数组 `edges` ，其中 `edges[i] = [a<sub>i</sub>, b<sub>i</sub>]` ，表示节点 `a<sub>i</sub>` 和 `b<sub>i</sub>` 在树中有一条边。

在每一个节点 `i` 处有一扇门。同时给你一个都是偶数的数组 `amount` ，其中 `amount[i]` 表示：

- 如果 `amount[i]` 的值是负数，那么它表示打开节点 `i` 处门扣除的分数。

- 如果 `amount[i]` 的值是正数，那么它表示打开节点 `i` 处门加上的分数。

游戏按照如下规则进行：

- 一开始，Alice 在节点 `0` 处，Bob 在节点 `bob` 处。

- 每一秒钟，Alice 和 Bob <strong>分别</strong> 移动到相邻的节点。Alice 朝着某个 <strong>叶子结点</strong> 移动，Bob 朝着节点 `0` 移动。

- 对于他们之间路径上的 <strong>每一个</strong> 节点，Alice 和 Bob 要么打开门并扣分，要么打开门并加分。注意：

- 如果门 <strong>已经打开</strong> （被另一个人打开），不会有额外加分也不会扣分。

- 如果 Alice 和 Bob <strong>同时</strong> 到达一个节点，他们会共享这个节点的加分或者扣分。换言之，如果打开这扇门扣 `c` 分，那么 Alice 和 Bob 分别扣 `c / 2` 分。如果这扇门的加分为 `c` ，那么他们分别加 `c / 2` 分。

- 如果 Alice 到达了一个叶子结点，她会停止移动。类似的，如果 Bob 到达了节点 `0` ，他也会停止移动。注意这些事件互相 <strong>独立</strong> ，不会影响另一方移动。

请你返回 Alice 朝最优叶子结点移动的 <strong>最大</strong> 净得分。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/10/29/eg1.png)

```
输入：edges = [[0,1],[1,2],[1,3],[3,4]], bob = 3, amount = [-2,4,2,-4,6]
输出：6
解释：
上图展示了输入给出的一棵树。游戏进行如下：
- Alice 一开始在节点 0 处，Bob 在节点 3 处。他们分别打开所在节点的门。
 Alice 得分为 -2 。
- Alice 和 Bob 都移动到节点 1 。
 因为他们同时到达这个节点，他们一起打开门并平分得分。
 Alice 的得分变为 -2 + (4 / 2) = 0 。
- Alice 移动到节点 3 。因为 Bob 已经打开了这扇门，Alice 得分不变。
 Bob 移动到节点 0 ，并停止移动。
- Alice 移动到节点 4 并打开这个节点的门，她得分变为 0 + 6 = 6 。
现在，Alice 和 Bob 都不能进行任何移动了，所以游戏结束。
Alice 无法得到更高分数。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/10/29/eg2.png)

```
输入：edges = [[0,1]], bob = 1, amount = [-7280,2350]
输出：-7280
解释：
Alice 按照路径 0->1 移动，同时 Bob 按照路径 1->0 移动。
所以 Alice 只打开节点 0 处的门，她的得分为 -7280 。
```

<strong>提示：</strong>

- `2 <= n <= 10⁵`

- `edges.length == n - 1`

- `edges[i].length == 2`

- `0 <= a<sub>i</sub>, b<sub>i</sub>< n`

- `a<sub>i</sub>!= b<sub>i</sub>`

- `edges` 表示一棵有效的树。

- `1 <= bob < n`

- `amount.length == n`

- `amount[i]` 是范围 `[-10⁴, 10⁴]` 之间的一个 <strong>偶数</strong> 。

## 二、思考过程

先抓住题目的对象与目标：**树上最大得分和路径**。它被标记为「树、深度优先搜索、广度优先搜索、图」，难度为「中等」。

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
    def mostProfitablePath(self, edges: List[List[int]], bob: int, amount: List[int]) -> int:
        n = len(amount)
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        parent = [-1] * n
        def dfs0(u, p):
            for v in adj[u]:
                if v != p:
                    parent[v] = u
                    dfs0(v, u)
        dfs0(0, -1)
        bobTime = {}
        x = bob
        t = 0
        while x != -1:
            bobTime[x] = t
            x = parent[x]
            t += 1
        ans = -10**18
        def dfs(u, p, d, cur):
            nonlocal ans
            bt = bobTime.get(u, 10**9)
            if d < bt:
                cur += amount[u]
            elif d == bt:
                cur += amount[u] // 2
            if u != 0 and len(adj[u]) == 1:
                ans = max(ans, cur)
                return
            for v in adj[u]:
                if v != p:
                    dfs(v, u, d + 1, cur)
        dfs(0, -1, 0, 0)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 4 行：`adj = [[] for _ in range(n)]` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；搜索函数展开状态空间 |
| 返回 | 第 32 行 `return`；第 37 行 `return ans` |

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
    A["读题：树上最大得分和路径"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

