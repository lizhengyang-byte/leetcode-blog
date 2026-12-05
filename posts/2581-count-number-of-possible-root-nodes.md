---
title: "2581. 统计可能的树根数目"
problem_id: "2581"
slug: "count-number-of-possible-root-nodes"
difficulty: "困难"
category: "动态规划"
tags: ["树", "深度优先搜索", "数组", "哈希表", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-number-of-possible-root-nodes/"
generated: "2026-12-05"
---

# 2581. 统计可能的树根数目

> **难度**：困难　**主题**：树 · 深度优先搜索 · 数组 · 哈希表 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-number-of-possible-root-nodes/)

## 一、题意与约束

Alice 有一棵 `n` 个节点的树，节点编号为 `0` 到 `n - 1` 。树用一个长度为 `n - 1` 的二维整数数组 `edges` 表示，其中 `edges[i] = [a<sub>i</sub>, b<sub>i</sub>]` ，表示树中节点 `a<sub>i</sub>` 和 `b<sub>i</sub>` 之间有一条边。

Alice 想要 Bob 找到这棵树的根。她允许 Bob 对这棵树进行若干次 <strong>猜测</strong> 。每一次猜测，Bob 做如下事情：

- 选择两个 <strong>不相等</strong> 的整数 `u` 和 `v` ，且树中必须存在边 `[u, v]` 。

- Bob 猜测树中 `u` 是 `v` 的 <strong>父节点</strong> 。

Bob 的猜测用二维整数数组 `guesses` 表示，其中 `guesses[j] = [u<sub>j</sub>, v<sub>j</sub>]` 表示 Bob 猜 `u<sub>j</sub>` 是 `v<sub>j</sub>` 的父节点。

Alice 非常懒，她不想逐个回答 Bob 的猜测，只告诉 Bob 这些猜测里面 <strong>至少</strong> 有 `k` 个猜测的结果为 `true` 。

给你二维整数数组 `edges` ，Bob 的所有猜测和整数 `k` ，请你返回可能成为树根的 <strong>节点数目</strong> 。如果没有这样的树，则返回 `0`。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/12/19/ex-1.png)

```
输入：edges = [[0,1],[1,2],[1,3],[4,2]], guesses = [[1,3],[0,1],[1,0],[2,4]], k = 3
输出：3
解释：
根为节点 0 ，正确的猜测为 [1,3], [0,1], [2,4]
根为节点 1 ，正确的猜测为 [1,3], [1,0], [2,4]
根为节点 2 ，正确的猜测为 [1,3], [1,0], [2,4]
根为节点 3 ，正确的猜测为 [1,0], [2,4]
根为节点 4 ，正确的猜测为 [1,3], [1,0]
节点 0 ，1 或 2 为根时，可以得到 3 个正确的猜测。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/12/19/ex-2.png)

```
输入：edges = [[0,1],[1,2],[2,3],[3,4]], guesses = [[1,0],[3,4],[2,1],[3,2]], k = 1
输出：5
解释：
根为节点 0 ，正确的猜测为 [3,4]
根为节点 1 ，正确的猜测为 [1,0], [3,4]
根为节点 2 ，正确的猜测为 [1,0], [2,1], [3,4]
根为节点 3 ，正确的猜测为 [1,0], [2,1], [3,2], [3,4]
根为节点 4 ，正确的猜测为 [1,0], [2,1], [3,2]
任何节点为根，都至少有 1 个正确的猜测。
```

<strong>提示：</strong>

- `edges.length == n - 1`

- `2 <= n <= 10⁵`

- `1 <= guesses.length <= 10⁵`

- `0 <= a<sub>i</sub>, b<sub>i</sub>, u<sub>j</sub>, v<sub>j</sub><= n - 1`

- `a<sub>i</sub>!= b<sub>i</sub>`

- `u<sub>j</sub>!= v<sub>j</sub>`

- `edges` 表示一棵有效的树。

- `guesses[j]` 是树中的一条边。

- `guesses` 是唯一的。

- `0 <= k <= guesses.length`

## 二、思考过程

先抓住题目的对象与目标：**统计可能的树根数目**。它被标记为「树、深度优先搜索、数组、哈希表」，难度为「困难」。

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
    def rootCount(self, edges: List[List[int]], guesses: List[List[int]], k: int) -> int:
        n = len(edges) + 1
        adj = [[] for _ in range(n)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        gs = set((u, v) for u, v in guesses)
        par = [-1] * n
        par[0] = 0
        order = [0]
        for u in order:
            for v in adj[u]:
                if par[v] == -1:
                    par[v] = u
                    order.append(v)
        val = [0] * n
        val[0] = sum(1 for u in range(1, n) if (par[u], u) in gs)
        ans = 1 if val[0] >= k else 0
        for u in order:
            for v in adj[u]:
                if par[v] == u:
                    val[v] = val[u] - (1 if (u, v) in gs else 0) + (1 if (v, u) in gs else 0)
                    if val[v] >= k:
                        ans += 1
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 5 行：`adj = [[] for _ in range(n)]` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 27 行 `return ans` |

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
    A["读题：统计可能的树根数目"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

