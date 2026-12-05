---
title: "3924. 有限重边的最小阈值路径"
problem_id: "3924"
slug: "minimum-threshold-path-with-limited-heavy-edges"
difficulty: "困难"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-threshold-path-with-limited-heavy-edges/"
generated: "2026-12-05"
---

# 3924. 有限重边的最小阈值路径

> **难度**：困难　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-threshold-path-with-limited-heavy-edges/)

## 一、题意与约束

给你一个有 `n` 个节点的无向加权图，节点编号从 0 到 `n - 1`。

该图由一个二维整数数组 `edges` 表示，其中每条边 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, w<sub>i</sub>]` 表示节点 `u<sub>i</sub>` 和 `v<sub>i</sub>` 之间存在一条权重为 `w<sub>i</sub>` 的无向边。

另外给你整数 `source`、`target` 和 `k`。

`threshold` 的值决定了一条边被认为是 <strong>轻的</strong>还是 <strong>重的</strong>：

- 

如果一条边的权重 <strong>小于</strong>或 <strong>等于</strong> `threshold`，则该边是 <strong>轻的</strong>。

- 

如果一条边的权重 <strong>大于</strong> `threshold`，则该边是 <strong>重的</strong>。

如果从 `source` 到 `target` 的路径包含 <strong>至多</strong> `k` 条重边，则该路径是 <strong>有效的</strong>。

返回使 `source` 到 `target` 之间 <strong>至少</strong>存在一条 <strong>有效</strong>路径的 <strong>最小整数</strong> `threshold`。如果不存在这样的路径，则返回 -1。

<strong>示例 1：</strong>​​​​​​​​​​​​​​

​​​​​​​

![题面示意图](https://assets.leetcode.com/uploads/2025/10/13/g6.png)

<strong>输入：</strong> n = 6, edges = [[0,1,5],[1,2,3],[3,4,4],[4,5,1],[1,4,2]], source = 0, target = 3, k = 1

<strong>输出：</strong> 4

<strong>解释：</strong>

使得从节点 0 到节点 3 的路径最多使用 1 条重边的最小 `threshold` 为 4。

- 

轻边：`[1, 2, 3]`, `[3, 4, 4]`, `[4, 5, 1]`, `[1, 4, 2]`

- 

重边：`[0, 1, 5]`

一条有效路径是 `0 → 1 → 4 → 3`。它只使用了 1 条重边（`[0, 1, 5]`），满足限制 `k = 1`。

任何更小的 `threshold` 都会导致无法在不超过 1 条重边的情况下到达节点 3。

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/10/12/g3_f.png)

<strong>输入：</strong> n = 6, edges = [[0,1,3],[1,2,4],[3,4,5],[4,5,6]], source = 0, target = 4, k = 1

<strong>输出：</strong> -1

<strong>解释：</strong>

从节点 0 到节点 4 没有路径。由于无法到达目标节点，因此输出为 -1。

<strong>示例 3：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/10/12/g5.png)

</strong>

<strong>输入：</strong> n = 4, edges = [[0,1,2],[1,2,2],[2,3,2],[3,0,2]], source = 0, target = 0, k = 0

<strong>输出：</strong> 0

<strong>解释：</strong>

源节点和目标节点是同一个节点。不需要遍历任何边，因此最小的 `threshold` 是 0。

<strong>提示：</strong>

- `1 <= n <= 10³​​​​​​​`

- `0 <= edges.length <= 10³​​​​​​​`

- `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, w<sub>i</sub>]`

- `0 <= u<sub>i</sub>, v<sub>i</sub>​​​​​​​ <= n - 1`

- `1 <= w<sub>i</sub>​​​​​​​ <= 10⁹`

- `0 <= source, target <= n - 1`

- `0 <= k <= edges.length`

## 二、思考过程

先抓住题目的对象与目标：**有限重边的最小阈值路径**。它被标记为「基础算法」，难度为「困难」。

第一层思考：先把输入、输出与约束形式化，再寻找可复用的子结构；用不变量约束每一步，最后检查边界与复杂度。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **综合算法**。形式化建模如下：

将问题抽象为状态空间 $(X,\to)$，解是一条从初始状态到目标状态的路径。若状态数为 $N$、平均分支为 $b$，朴素搜索代价约为 $O(b^d)$；利用记忆化或单调性可把已计算状态折叠为 $O(N)$。

![综合算法结构示意图](../assets/diagrams/general.svg)

*图：四步框架：形式化、建模、求解、验证。*

## 四、算法设计

1. 形式化输入输出
2. 选择状态表示
3. 迭代或递归求解
4. 验证边界

## 五、代码实现

```python3

class Solution:
    def minimumThreshold(self, n: int, edges: list[list[int]], source: int, target: int, k: int) -> int:
        from collections import deque
        if source == target:
            return 0
        adj = [[] for _ in range(n)]
        ws = set()
        for u, v, w in edges:
            adj[u].append((v, w))
            adj[v].append((u, w))
            ws.add(w)
        INF = 10**9
        def feasible(t):
            d = [INF] * n
            d[source] = 0
            dq = deque([source])
            while dq:
                u = dq.popleft()
                du = d[u]
                if du > k:
                    continue
                for v, w in adj[u]:
                    nd = du + (1 if w > t else 0)
                    if nd < d[v] and nd <= k:
                        d[v] = nd
                        if w > t:
                            dq.append(v)
                        else:
                            dq.appendleft(v)
            return d[target] <= k
        cands = [0] + sorted(ws)
        if not feasible(cands[-1]):
            return -1
        lo, hi = 0, len(cands) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if feasible(cands[mid]):
                hi = mid
            else:
                lo = mid + 1
        return cands[lo]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 7 行：`adj = [[] for _ in range(n)]` |
| 分支 | 9 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 6 行 `return 0`；第 31 行 `return d[target] <= k` |

代码的骨架是“维护 综合算法 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对状态数或递归深度归纳：初始状态正确；每次转移只依赖已证明正确的状态，终止时得到目标解。

## 八、复杂度分析

- **时间**：O(n)（线性扫描）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 输入为空
- 答案不存在
- 极端数据规模

## 十、算法地图

```mermaid
flowchart LR
    A["读题：有限重边的最小阈值路径"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

