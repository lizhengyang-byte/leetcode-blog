---
title: "834. 树中距离之和"
problem_id: "834"
slug: "sum-of-distances-in-tree"
difficulty: "困难"
category: "动态规划"
tags: ["树", "深度优先搜索", "图", "动态规划", "树形 DP"]
language: "Python 3"
source: "https://leetcode.cn/problems/sum-of-distances-in-tree/"
generated: "2026-12-05"
---

# 834. 树中距离之和

> **难度**：困难　**主题**：树 · 深度优先搜索 · 图 · 动态规划 · 树形 DP　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/sum-of-distances-in-tree/)

## 一、题意与约束

给定一个无向、连通的树。树中有 `n` 个标记为 `0...n-1` 的节点以及 `n-1` 条边 。

给定整数 `n` 和数组 `edges` ， `edges[i] = [a<sub>i</sub>, b<sub>i</sub>]`表示树中的节点 `a<sub>i</sub>` 和 `b<sub>i</sub>` 之间有一条边。

返回长度为 `n` 的数组 `answer` ，其中 `answer[i]` 是树中第 `i` 个节点与所有其他节点之间的距离之和。

<strong>示例 1:</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/07/23/lc-sumdist1.jpg)

```
输入: n = 6, edges = [[0,1],[0,2],[2,3],[2,4],[2,5]]
输出: [8,12,6,10,10,10]
解释: 树如图所示。
我们可以计算出 dist(0,1) + dist(0,2) + dist(0,3) + dist(0,4) + dist(0,5) 
也就是 1 + 1 + 2 + 2 + 2 = 8。 因此，answer[0] = 8，以此类推。
```

<strong>示例 2:</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/07/23/lc-sumdist2.jpg)

```
输入: n = 1, edges = []
输出: [0]
```

<strong>示例 3:</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/07/23/lc-sumdist3.jpg)

```
输入: n = 2, edges = [[1,0]]
输出: [1,1]
```

<strong>提示:</strong>

- `1 <= n <= 3 * 10⁴`

- `edges.length == n - 1`

- `edges[i].length == 2`

- `0 <= a<sub>i</sub>, b<sub>i</sub>< n`

- `a<sub>i</sub>!= b<sub>i</sub>`

- 给定的输入保证为有效的树

## 二、思考过程

先抓住题目的对象与目标：**树中距离之和**。它被标记为「树、深度优先搜索、图、动态规划」，难度为「困难」。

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
    def sumOfDistancesInTree(self, n: int, edges: list[list[int]]) -> list[int]:
        g = [[] for _ in range(n)]
        for u, v in edges:
            g[u].append(v); g[v].append(u)
        parent = [-1] * n; depth = [0] * n; order = []
        stack = [0]; parent[0] = -2
        while stack:
            u = stack.pop(); order.append(u)
            for v in g[u]:
                if v != parent[u]:
                    parent[v] = u; depth[v] = depth[u] + 1; stack.append(v)
        size = [1] * n; res = [0] * n
        res[0] = sum(depth)
        for u in reversed(order):
            for v in g[u]:
                if v != parent[u]:
                    size[u] += size[v]
        for u in order:
            for v in g[u]:
                if v != parent[u]:
                    res[v] = res[u] - size[v] + (n - size[v])
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 3 行：`g = [[] for _ in range(n)]` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 栈保存待处理状态 |
| 返回 | 第 23 行 `return res` |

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
    A["读题：树中距离之和"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

