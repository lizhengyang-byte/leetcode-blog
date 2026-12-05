---
title: "2872. 可以被 K 整除连通块的最大数目"
problem_id: "2872"
slug: "maximum-number-of-k-divisible-components"
difficulty: "困难"
category: "树与递归"
tags: ["树", "深度优先搜索"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-number-of-k-divisible-components/"
generated: "2026-12-05"
---

# 2872. 可以被 K 整除连通块的最大数目

> **难度**：困难　**主题**：树 · 深度优先搜索　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-number-of-k-divisible-components/)

## 一、题意与约束

给你一棵 `n` 个节点的无向树，节点编号为 `0` 到 `n - 1` 。给你整数 `n` 和一个长度为 `n - 1` 的二维整数数组 `edges` ，其中 `edges[i] = [a<sub>i</sub>, b<sub>i</sub>]` 表示树中节点 `a<sub>i</sub>` 和 `b<sub>i</sub>` 有一条边。

同时给你一个下标从 <strong>0</strong> 开始长度为 `n` 的整数数组 `values` ，其中 `values[i]` 是第 `i` 个节点的 <strong>值</strong> 。再给你一个整数 `k` 。

你可以从树中删除一些边，也可以一条边也不删，得到若干连通块。一个 <strong>连通块的值</strong> 定义为连通块中所有节点值之和。如果所有连通块的值都可以被 `k` 整除，那么我们说这是一个 <strong>合法分割</strong> 。

请你返回所有合法分割中，<strong>连通块数目的最大值</strong> 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/08/07/example12-cropped2svg.jpg)

```
输入：n = 5, edges = [[0,2],[1,2],[1,3],[2,4]], values = [1,8,1,4,4], k = 6
输出：2
解释：我们删除节点 1 和 2 之间的边。这是一个合法分割，因为：
- 节点 1 和 3 所在连通块的值为 values[1] + values[3] = 12 。
- 节点 0 ，2 和 4 所在连通块的值为 values[0] + values[2] + values[4] = 6 。
最多可以得到 2 个连通块的合法分割。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/08/07/example21svg-1.jpg)

```
输入：n = 7, edges = [[0,1],[0,2],[1,3],[1,4],[2,5],[2,6]], values = [3,0,6,1,5,2,1], k = 3
输出：3
解释：我们删除节点 0 和 2 ，以及节点 0 和 1 之间的边。这是一个合法分割，因为：
- 节点 0 的连通块的值为 values[0] = 3 。
- 节点 2 ，5 和 6 所在连通块的值为 values[2] + values[5] + values[6] = 9 。
- 节点 1 ，3 和 4 的连通块的值为 values[1] + values[3] + values[4] = 6 。
最多可以得到 3 个连通块的合法分割。
```

<strong>提示：</strong>

- `1 <= n <= 3 * 10⁴`

- `edges.length == n - 1`

- `edges[i].length == 2`

- `0 <= a<sub>i</sub>, b<sub>i</sub>< n`

- `values.length == n`

- `0 <= values[i] <= 10⁹`

- `1 <= k <= 10⁹`

- `values` 之和可以被 `k` 整除。

- 输入保证 `edges` 是一棵无向树。

## 二、思考过程

先抓住题目的对象与目标：**可以被 K 整除连通块的最大数目**。它被标记为「树、深度优先搜索」，难度为「困难」。

第一层思考：树的结构天然递归：整棵树的答案由若干子树的答案组合而成。先定义子问题返回什么，再决定先序、后序或层序合并。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **树与递归**。形式化建模如下：

以 $u$ 为根的子树记为 $T(u)$。若子问题的解为 $F(u)$，常见合并式为
$$F(u)=\bigoplus_{v\in child(u)} F(v)\ \oplus\ val(u),$$
其中 $\oplus$ 依题意取和、最值或计数。递归深度等于树高 $h$，最坏 $h=n$。

![树与递归结构示意图](../assets/diagrams/tree.svg)

*图：子树分解：递归返回值合并为父节点答案。*

## 四、算法设计

1. 定义递归函数返回值
2. 处理空节点
3. 递归子树并合并
4. 返回当前子树答案

## 五、代码实现

```python3

class Solution:
    def maxKDivisibleComponents(self, n: int, edges: List[List[int]], values: List[int], k: int) -> int:
        adj = [[] for _ in range(n)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        par = [-1] * n
        par[0] = -2
        order = [0]
        for u in order:
            for v in adj[u]:
                if par[v] == -1:
                    par[v] = u
                    order.append(v)
        sm = list(values)
        cnt = 0
        for u in reversed(order):
            if sm[u] % k == 0:
                cnt += 1
            if par[u] >= 0:
                sm[par[u]] += sm[u]
        return cnt

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 4 行：`adj = [[] for _ in range(n)]` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 23 行 `return cnt` |

代码的骨架是“维护 树与递归 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对树高归纳：叶子直接成立；若所有子树答案正确，则父节点按定义合并后正确。

## 八、复杂度分析

- **时间**：O(n)（每个节点访问常数次）或 O(n log n)
- **空间**：O(h) 递归栈，h 为树高

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空节点
- 单节点
- 递归深度与栈溢出

## 十、算法地图

```mermaid
flowchart LR
    A["读题：可以被 K 整除连通块的最大数目"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

