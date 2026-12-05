---
title: "2920. 收集所有金币可获得的最大积分"
problem_id: "2920"
slug: "maximum-points-after-collecting-coins-from-all-nodes"
difficulty: "困难"
category: "动态规划"
tags: ["位运算", "树", "深度优先搜索", "记忆化", "数组", "动态规划", "树形 DP"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-points-after-collecting-coins-from-all-nodes/"
generated: "2026-12-05"
---

# 2920. 收集所有金币可获得的最大积分

> **难度**：困难　**主题**：位运算 · 树 · 深度优先搜索 · 记忆化 · 数组 · 动态规划 · 树形 DP　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-points-after-collecting-coins-from-all-nodes/)

## 一、题意与约束

有一棵由 `n` 个节点组成的无向树，以 `0` 为根节点，节点编号从 `0` 到 `n - 1` 。给你一个长度为 `n - 1` 的二维 <strong>整数</strong> 数组 `edges` ，其中 `edges[i] = [a<sub>i</sub>, b<sub>i</sub>]` 表示在树上的节点 `a<sub>i</sub>` 和 `b<sub>i</sub>` 之间存在一条边。另给你一个下标从 <strong>0</strong> 开始、长度为 `n` 的数组 `coins` 和一个整数 `k` ，其中 `coins[i]` 表示节点 `i` 处的金币数量。

从根节点开始，你必须收集所有金币。要想收集节点上的金币，必须先收集该节点的祖先节点上的金币。

节点 `i` 上的金币可以用下述方法之一进行收集：

- 收集所有金币，得到共计 `coins[i] - k` 点积分。如果 `coins[i] - k` 是负数，你将会失去 `abs(coins[i] - k)` 点积分。

- 收集所有金币，得到共计 `floor(coins[i] / 2)` 点积分。如果采用这种方法，节点 `i` 子树中所有节点 `j` 的金币数 `coins[j]` 将会减少至 `floor(coins[j] / 2)` 。

返回收集 <strong>所有</strong> 树节点的金币之后可以获得的最大积分。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/09/18/ex1-copy.png)

```
输入：edges = [[0,1],[1,2],[2,3]], coins = [10,10,3,3], k = 5
输出：11 
解释：
使用第一种方法收集节点 0 上的所有金币。总积分 = 10 - 5 = 5 。
使用第一种方法收集节点 1 上的所有金币。总积分 = 5 + (10 - 5) = 10 。
使用第二种方法收集节点 2 上的所有金币。所以节点 3 上的金币将会变为 floor(3 / 2) = 1 ，总积分 = 10 + floor(3 / 2) = 11 。
使用第二种方法收集节点 3 上的所有金币。总积分 = 11 + floor(1 / 2) = 11.
可以证明收集所有节点上的金币能获得的最大积分是 11 。 
```

<strong>示例 2：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/09/18/ex2.png)

</strong>

```
输入：edges = [[0,1],[0,2]], coins = [8,4,4], k = 0
输出：16
解释：
使用第一种方法收集所有节点上的金币，因此，总积分 = (8 - 0) + (4 - 0) + (4 - 0) = 16 。
```

<strong>提示：</strong>

- `n == coins.length`

- `2 <= n <= 10⁵`

- `0 <= coins[i] <= 10⁴`

- `edges.length == n - 1`

- `0 <= edges[i][0], edges[i][1] < n`

- `0 <= k <= 10⁴`

## 二、思考过程

先抓住题目的对象与目标：**收集所有金币可获得的最大积分**。它被标记为「位运算、树、深度优先搜索、记忆化」，难度为「困难」。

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
    def maximumPoints(self, edges: List[List[int]], coins: List[int], k: int) -> int:
        n = len(coins)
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
        L = max(coins).bit_length() + 2
        dp = [[0] * (L + 1) for _ in range(n)]
        for u in reversed(order):
            cv = coins[u]
            for x in range(L + 1):
                val = cv >> x
                ch = adj[u]
                a = val - k
                b = val // 2
                for v in ch:
                    if par[v] == u:
                        a += dp[v][x]
                        b += dp[v][x + 1] if x + 1 <= L else 0
                dp[u][x] = a if a > b else b
        return dp[0][0]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 5 行：`adj = [[] for _ in range(n)]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 31 行 `return dp[0][0]` |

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
    A["读题：收集所有金币可获得的最大积分"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

