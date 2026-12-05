---
title: "3887. 增量偶权环查询"
problem_id: "3887"
slug: "incremental-even-weighted-cycle-queries"
difficulty: "困难"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/incremental-even-weighted-cycle-queries/"
generated: "2026-12-05"
---

# 3887. 增量偶权环查询

> **难度**：困难　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/incremental-even-weighted-cycle-queries/)

## 一、题意与约束

给你一个正整数 `n`。

有一个由 `n` 个节点组成的<strong>无向图</strong>，节点的编号从 0 到 `n - 1`。最初，这个图没有任何边。

你还得到一个二维整数数组 `edges`，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, w<sub>i</sub>]` 表示一条连接节点 `u<sub>i</sub>` 和 `v<sub>i</sub>` 的边，边的权重为 `w<sub>i</sub>`。权重 `w<sub>i</sub>` 要么是 0，要么是 1。

按照给定顺序处理 `edges` 中的每一条边。对于每条边，如果将其添加到图中后，图中的<strong>每个环</strong> 的边权和依然是<strong>偶数</strong>，那么将这条边添加到图中。

返回一个整数，表示最终成功添加到图中的边的数量。

<strong>示例 1：</strong>

<strong>输入：</strong> n = 3, edges = [[0,1,1],[1,2,1],[0,2,1]]

<strong>输出：</strong> 2

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2026/03/21/hmadizgovu.png)

- `[0, 1, 1]`：添加节点 0 和节点 1 之间的边，权重为 1。

- `[1, 2, 1]`：添加节点 1 和节点 2 之间的边，权重为 1。

- `[0, 2, 1]`：节点 0 和节点 2 之间的边（图中的虚线）不被添加，因为环 `0 - 1 - 2 - 0` 的边权和为 `1 + 1 + 1 = 3`（奇数）。

<strong>示例 2：</strong>

<strong>输入：</strong> n = 3, edges = [[0,1,1],[1,2,1],[0,2,0]]

<strong>输出：</strong> 3

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2026/03/21/rbdgrefwok.png)

- `[0, 1, 1]`：添加节点 0 和节点 1 之间的边，权重为 1。

- `[1, 2, 1]`：添加节点 1 和节点 2 之间的边，权重为 1。

- `[0, 2, 0]`：添加节点 0 和节点 2 之间的边，权重为 0。

- 注意，环 `0 - 1 - 2 - 0` 的边权和为 `1 + 1 + 0 = 2`（偶数）。

<strong>提示：</strong>

- `3 <= n <= 5 * 10⁴`

- `1 <= edges.length <= 5 * 10⁴`

- `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, w<sub>i</sub>]`

- `0 <= u<sub>i</sub>< v<sub>i</sub>< n`

- 所有边都是唯一的。

- `w<sub>i</sub>= 0` 或 `w<sub>i</sub>= 1`

## 二、思考过程

先抓住题目的对象与目标：**增量偶权环查询**。它被标记为「基础算法」，难度为「困难」。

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
from typing import List

class Solution:
    def numberOfEdgesAdded(self, n: int, edges: List[List[int]]) -> int:
        parent = list(range(n))
        xr = [0] * n
        rank = [0] * n

        def find(x):
            if parent[x] == x:
                return x, 0
            r, p = find(parent[x])
            xr[x] ^= p
            parent[x] = r
            return parent[x], xr[x]

        cnt = 0
        for u, v, w in edges:
            ru, pu = find(u)
            rv, pv = find(v)
            if ru == rv:
                if (pu ^ pv ^ w) != 0:
                    continue
                cnt += 1
            else:
                if rank[ru] < rank[rv]:
                    ru, rv = rv, ru
                    pu, pv = pv, pu
                parent[rv] = ru
                xr[rv] = pu ^ pv ^ w
                if rank[ru] == rank[rv]:
                    rank[ru] += 1
                cnt += 1
        return cnt

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 18 行：`for u, v, w in edges:` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 11 行 `return x, 0`；第 15 行 `return parent[x], xr[x]` |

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
    A["读题：增量偶权环查询"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

