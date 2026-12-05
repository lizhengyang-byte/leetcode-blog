---
title: "2973. 树中每个节点放置的金币数目"
problem_id: "2973"
slug: "find-number-of-coins-to-place-in-tree-nodes"
difficulty: "困难"
category: "动态规划"
tags: ["树", "深度优先搜索", "动态规划", "排序", "树形 DP", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-number-of-coins-to-place-in-tree-nodes/"
generated: "2026-12-05"
---

# 2973. 树中每个节点放置的金币数目

> **难度**：困难　**主题**：树 · 深度优先搜索 · 动态规划 · 排序 · 树形 DP · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-number-of-coins-to-place-in-tree-nodes/)

## 一、题意与约束

给你一棵 `n` 个节点的 <strong>无向</strong> 树，节点编号为 `0` 到 `n - 1` ，树的根节点在节点 `0` 处。同时给你一个长度为 `n - 1` 的二维整数数组 `edges` ，其中 `edges[i] = [a<sub>i</sub>, b<sub>i</sub>]` 表示树中节点 `a<sub>i</sub>` 和 `b<sub>i</sub>` 之间有一条边。

给你一个长度为 `n` 下标从 <strong>0</strong> 开始的整数数组 `cost` ，其中 `cost[i]` 是第 `i` 个节点的 <strong>开销</strong> 。

你需要在树中每个节点都放置金币，在节点 `i` 处的金币数目计算方法如下：

- 如果节点 `i` 对应的子树中的节点数目小于 `3` ，那么放 `1` 个金币。

- 否则，计算节点 `i` 对应的子树内 `3` 个不同节点的开销乘积的 <strong>最大值</strong> ，并在节点 `i` 处放置对应数目的金币。如果最大乘积是 <strong>负数</strong> ，那么放置 `0` 个金币。

请你返回一个长度为 `n` 的数组<em></em>`coin` ，`coin[i]`是节点 `i` 处的金币数目。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/11/09/screenshot-2023-11-10-012641.png)

```
输入：edges = [[0,1],[0,2],[0,3],[0,4],[0,5]], cost = [1,2,3,4,5,6]
输出：[120,1,1,1,1,1]
解释：在节点 0 处放置 6 * 5 * 4 = 120 个金币。所有其他节点都是叶子节点，子树中只有 1 个节点，所以其他每个节点都放 1 个金币。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/11/09/screenshot-2023-11-10-012614.png)

```
输入：edges = [[0,1],[0,2],[1,3],[1,4],[1,5],[2,6],[2,7],[2,8]], cost = [1,4,2,3,5,7,8,-4,2]
输出：[280,140,32,1,1,1,1,1,1]
解释：每个节点放置的金币数分别为：
- 节点 0 处放置 8 * 7 * 5 = 280 个金币。
- 节点 1 处放置 7 * 5 * 4 = 140 个金币。
- 节点 2 处放置 8 * 2 * 2 = 32 个金币。
- 其他节点都是叶子节点，子树内节点数目为 1 ，所以其他每个节点都放 1 个金币。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/11/09/screenshot-2023-11-10-012513.png)

```
输入：edges = [[0,1],[0,2]], cost = [1,2,-2]
输出：[0,1,1]
解释：节点 1 和 2 都是叶子节点，子树内节点数目为 1 ，各放置 1 个金币。节点 0 处唯一的开销乘积是 2 * 1 * -2 = -4 。所以在节点 0 处放置 0 个金币。
```

<strong>提示：</strong>

- `2 <= n <= 2 * 10⁴`

- `edges.length == n - 1`

- `edges[i].length == 2`

- `0 <= a<sub>i</sub>, b<sub>i</sub>< n`

- `cost.length == n`

- `1 <= |cost[i]| <= 10⁴`

- `edges` 一定是一棵合法的树。

## 二、思考过程

先抓住题目的对象与目标：**树中每个节点放置的金币数目**。它被标记为「树、深度优先搜索、动态规划、排序」，难度为「困难」。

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
    def placedCoins(self, edges: List[List[int]], cost: List[int]) -> List[int]:
        n = len(cost)
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        parent = [-1] * n
        parent[0] = -2
        order = [0]
        for u in order:
            for w in adj[u]:
                if parent[w] == -1:
                    parent[w] = u
                    order.append(w)
        sz = [1] * n
        keep = [None] * n
        ans = [1] * n
        for u in reversed(order):
            vals = [cost[u]]
            s = 1
            for w in adj[u]:
                if parent[w] == u:
                    s += sz[w]
                    vals.extend(keep[w])
            sz[u] = s
            vals.sort()
            if s < 3:
                ans[u] = 1
            else:
                best = vals[-1] * vals[-2] * vals[-3]
                p2 = vals[-1] * vals[0] * vals[1]
                if p2 > best:
                    best = p2
                ans[u] = best if best > 0 else 0
            if len(vals) > 5:
                keep[u] = vals[:2] + vals[-3:]
            else:
                keep[u] = vals
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 5 行：`adj = [[] for _ in range(n)]` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 41 行 `return ans` |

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
    A["读题：树中每个节点放置的金币数目"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

