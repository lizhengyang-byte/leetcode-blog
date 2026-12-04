---
title: "2612. 最少翻转操作数"
problem_id: "2612"
slug: "minimum-reverse-operations"
difficulty: "困难"
category: "图论"
tags: ["广度优先搜索", "并查集", "数组", "哈希表", "有序集合"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-reverse-operations/"
generated: "2026-12-04"
---

# 2612. 最少翻转操作数

> **难度**：困难　**主题**：广度优先搜索 · 并查集 · 数组 · 哈希表 · 有序集合　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-reverse-operations/)

## 一、题意与约束

给定一个整数 `n` 和一个整数 `p`，它们表示一个长度为 `n` 且除了下标为 `p` 处是 `1` 以外，其他所有数都是 `0` 的数组 `arr`。同时给定一个整数数组 `banned` ，它包含数组中的一些限制位置。在 `arr` 上进行下列操作：

- 如果单个 1 不在 `banned` 中的位置上，反转大小为 `k` 的 <strong>子数组</strong>。

返回一个包含 `n` 个结果的整数数组 `answer`，其中第 `i` 个结果是将 `1` 放到位置 `i` 处所需的 <strong>最少</strong> 翻转操作次数，如果无法放到位置 `i` 处，此数为 `-1` 。

<strong>示例 1：</strong>

<strong>输入：</strong>n = 4, p = 0, banned = [1,2], k = 4

<strong>输出：</strong>[0,-1,-1,1]

<strong>解释：</strong>

- 一开始 1 位于位置 0，因此我们需要在位置 0 上的操作数是 0。

- 我们不能将 1 放置在被禁止的位置上，所以位置 1 和 2 的答案是 -1。

- 执行大小为 4 的操作以反转整个数组。

- 在一次操作后，1 位于位置 3，因此位置 3 的答案是 1。

<strong>示例 2：</strong>

<strong>输入：</strong>n = 5, p = 0, banned = [2,4], k = 3

<strong>输出：</strong>[0,-1,-1,-1,-1]

<strong>解释：</strong>

- 一开始 1 位于位置 0，因此我们需要在位置 0 上的操作数是 0。

- 我们不能在 `[0, 2]` 的子数组位置上执行操作，因为位置 2 在 banned 中。

- 由于 1 不能够放置在位置 2 上，使用更多操作将 1 放置在其它位置上是不可能的。

<strong>示例 3：</strong>

<strong>输入：</strong>n = 4, p = 2, banned = [0,1,3], k = 1

<strong>输出：</strong>[-1,-1,0,-1]

<strong>解释：</strong>

执行大小为 1 的操作，且 1 永远不会改变位置。

<strong>提示：</strong>

- `1 <= n <= 10⁵`

- `0 <= p <= n - 1`

- `0 <= banned.length <= n - 1`

- `0 <= banned[i] <= n - 1`

- `1 <= k <= n`

- `banned[i] != p`

- `banned` 中的值 <strong>互不相同</strong> 。

## 二、思考过程

先抓住题目的对象与目标：**最少翻转操作数**。它被标记为「广度优先搜索、并查集、数组、哈希表」，难度为「困难」。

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
    def minReverseOperations(self, n: int, p: int, banned: List[int], k: int) -> List[int]:
        ban = [False] * n
        for b in banned:
            ban[b] = True
        ans = [-1] * n
        ans[p] = 0
        # successor DSU over allowed positions by parity
        arrs = []
        pars = []
        for r in (0, 1):
            arrs.append([i for i in range(r, n, 2) if not ban[i]])
            m = len(arrs[-1])
            pars.append(list(range(m + 1)))

        def find(t, x):
            par = pars[t]
            root = x
            while par[root] != root:
                root = par[root]
            while par[x] != root:
                par[x], x = root, par[x]
            return root

        # remove p from its parity set
        r0 = p & 1
        a = arrs[r0]
        idx = bisect.bisect_left(a, p)
        if idx < len(a) and a[idx] == p:
            pars[r0][idx] = idx + 1
        dist = 0
        frontier = [p]
        while frontier:
            nxt = []
            for i in frontier:
                lo = max(0, i - k + 1)
                hi = min(i, n - k)
                if lo > hi:
                    continue
                jmin = 2 * lo + k - 1 - i
                jmax = 2 * hi + k - 1 - i
                t = jmin & 1
                a = arrs[t]
                idx = find(t, bisect.bisect_left(a, jmin))
                while idx < len(a) and a[idx] <= jmax:
                    j = a[idx]
                    ans[j] = dist + 1
                    nxt.append(j)
                    pars[t][idx] = idx + 1
                    idx = find(t, idx + 1)
            frontier = nxt
            dist += 1
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 5 行：`for b in banned:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 24 行 `return root`；第 54 行 `return ans` |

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
    A["读题：最少翻转操作数"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

