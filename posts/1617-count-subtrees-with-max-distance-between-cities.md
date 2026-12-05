---
title: "1617. 统计子树中城市之间最大距离"
problem_id: "1617"
slug: "count-subtrees-with-max-distance-between-cities"
difficulty: "困难"
category: "动态规划"
tags: ["位运算", "树", "动态规划", "位掩码", "枚举"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-subtrees-with-max-distance-between-cities/"
generated: "2026-12-05"
---

# 1617. 统计子树中城市之间最大距离

> **难度**：困难　**主题**：位运算 · 树 · 动态规划 · 位掩码 · 枚举　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-subtrees-with-max-distance-between-cities/)

## 一、题意与约束

给你 `n` 个城市，编号为从 `1` 到 `n` 。同时给你一个大小为 `n-1` 的数组 `edges` ，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>]` 表示城市 `u<sub>i</sub>` 和 `v<sub>i</sub>`<sub></sub>之间有一条双向边。题目保证任意城市之间只有唯一的一条路径。换句话说，所有城市形成了一棵 <strong>树</strong> 。

一棵 <strong>子树</strong> 是城市的一个子集，且子集中任意城市之间可以通过子集中的其他城市和边到达。两个子树被认为不一样的条件是至少有一个城市在其中一棵子树中存在，但在另一棵子树中不存在。

对于 `d` 从 `1` 到 `n-1` ，请你找到城市间 <strong>最大距离</strong> 恰好为 `d` 的所有子树数目。

请你返回一个大小为 `n-1` 的数组，其中第<em></em>`d`<em></em>个元素（<strong>下标从 1 开始</strong>）是城市间 <strong>最大距离</strong> 恰好等于 `d` 的子树数目。

<strong>请注意</strong>，两个城市间距离定义为它们之间需要经过的边的数目。

<strong>示例 1：</strong>

<strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/10/11/p1.png)

</strong>

```
输入：n = 4, edges = [[1,2],[2,3],[2,4]]
输出：[3,4,0]
解释：
子树 {1,2}, {2,3} 和 {2,4} 最大距离都是 1 。
子树 {1,2,3}, {1,2,4}, {2,3,4} 和 {1,2,3,4} 最大距离都为 2 。
不存在城市间最大距离为 3 的子树。
```

<strong>示例 2：</strong>

```
输入：n = 2, edges = [[1,2]]
输出：[1]
```

<strong>示例 3：</strong>

```
输入：n = 3, edges = [[1,2],[2,3]]
输出：[2,1]
```

<strong>提示：</strong>

- `2 <= n <= 15`

- `edges.length == n-1`

- `edges[i].length == 2`

- `1 <= u<sub>i</sub>, v<sub>i</sub><= n`

- 题目保证 `(u<sub>i</sub>, v<sub>i</sub>)` 所表示的边互不相同。

## 二、思考过程

先抓住题目的对象与目标：**统计子树中城市之间最大距离**。它被标记为「位运算、树、动态规划、位掩码」，难度为「困难」。

第一层思考：把“求一个最优值/方案数”转成“求一组状态的值”。先确定最后一步从哪里来，再倒推状态转移；用表格保存重叠子问题的答案，避免重复搜索。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **动态规划**。形式化建模如下：

设状态集合为 $S$，$dp[s]$ 表示到达状态 $s$ 的最优值或方案数。转移写作
$$dp[s]=\operatorname*{opt}_{t\in \operatorname{pre}(s)}\lbrace dp[t]\oplus w(t,s)\rbrace,$$
其中 $\operatorname{pre}(s)$ 是前驱集合，$\oplus$ 依题意取加、取最小或计数相加。初始状态满足 $dp[s_0]=base$，最终答案是目标状态的值。

![动态规划结构示意图](../assets/diagrams/dp.svg)

*图：状态依赖图：先算前驱，再算当前状态。*

## 四、算法设计

1. 定义状态与答案的对应关系
2. 写出转移方程和初值
3. 按依赖顺序递推
4. 从目标状态取答案

## 五、代码实现

```python3
class Solution:
    def countSubgraphsForEachDiameter(self, n, edges):
        adj = [[False] * n for _ in range(n)]
        nb = [[] for _ in range(n)]
        for u, v in edges:
            u -= 1
            v -= 1
            adj[u][v] = adj[v][u] = True
            nb[u].append(v)
            nb[v].append(u)
        res = [0] * n
        for mask in range(1, 1 << n):
            nodes = [i for i in range(n) if (mask >> i) & 1]
            if len(nodes) < 2:
                continue
            start = nodes[0]
            seen = {start}
            stack = [start]
            while stack:
                u = stack.pop()
                for v in nb[u]:
                    if adj[u][v] and ((mask >> v) & 1) and v not in seen:
                        seen.add(v)
                        stack.append(v)
            if len(seen) != len(nodes):
                continue
            diam = 0
            for s in nodes:
                dist = {s: 0}
                q = [s]
                idx = 0
                while idx < len(q):
                    u = q[idx]
                    idx += 1
                    for v in nb[u]:
                        if adj[u][v] and ((mask >> v) & 1) and v not in dist:
                            dist[v] = dist[u] + 1
                            q.append(v)
                diam = max(diam, max(dist.values()))
            res[diam] += 1
        return res[1:n]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 10 处循环；首个循环在第 3 行：`adj = [[False] * n for _ in range(n)]` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引；栈保存待处理状态 |
| 返回 | 第 41 行 `return res[1:n]` |

代码的骨架是“维护 动态规划 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

归纳假设：所有前驱状态的最优值已正确。转移枚举了到达当前状态的最后一步，故不漏解；取最优或计数相加保持最优性/计数完备性。

## 八、复杂度分析

- **时间**：O(状态数 × 单状态转移数)，常见为 O(n)、O(n²) 或 O(n·W)
- **空间**：O(状态数)，可用滚动数组压缩

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 初始化是否覆盖空状态/长度为 1 的状态
- 转移顺序是否保证前驱先算
- 答案取最大值还是计数相加

## 十、算法地图

```mermaid
flowchart LR
    A["读题：统计子树中城市之间最大距离"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

