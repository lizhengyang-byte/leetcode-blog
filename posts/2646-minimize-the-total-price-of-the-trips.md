---
title: "2646. 最小化旅行的价格总和"
problem_id: "2646"
slug: "minimize-the-total-price-of-the-trips"
difficulty: "困难"
category: "动态规划"
tags: ["树", "深度优先搜索", "图", "数组", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimize-the-total-price-of-the-trips/"
generated: "2026-12-05"
---

# 2646. 最小化旅行的价格总和

> **难度**：困难　**主题**：树 · 深度优先搜索 · 图 · 数组 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimize-the-total-price-of-the-trips/)

## 一、题意与约束

现有一棵无向、无根的树，树中有 `n` 个节点，按从 `0` 到 `n - 1` 编号。给你一个整数 `n` 和一个长度为 `n - 1` 的二维整数数组 `edges` ，其中 `edges[i] = [a<sub>i</sub>, b<sub>i</sub>]` 表示树中节点 `a<sub>i</sub>` 和 `b<sub>i</sub>` 之间存在一条边。

每个节点都关联一个价格。给你一个整数数组 `price` ，其中 `price[i]` 是第 `i` 个节点的价格。

给定路径的 <strong>价格总和</strong> 是该路径上所有节点的价格之和。

另给你一个二维整数数组 `trips` ，其中 `trips[i] = [start<sub>i</sub>, end<sub>i</sub>]` 表示您从节点 `start<sub>i</sub>` 开始第 `i` 次旅行，并通过任何你喜欢的路径前往节点 `end<sub>i</sub>` 。

在执行第一次旅行之前，你可以选择一些 <strong>非相邻节点</strong> 并将价格减半。

返回执行所有旅行的最小价格总和。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/03/16/diagram2.png)

```
输入：n = 4, edges = [[0,1],[1,2],[1,3]], price = [2,2,10,6], trips = [[0,3],[2,1],[2,3]]
输出：23
解释：
上图表示将节点 2 视为根之后的树结构。第一个图表示初始树，第二个图表示选择节点 0 、2 和 3 并使其价格减半后的树。
第 1 次旅行，选择路径 [0,1,3] 。路径的价格总和为 1 + 2 + 3 = 6 。
第 2 次旅行，选择路径 [2,1] 。路径的价格总和为 2 + 5 = 7 。
第 3 次旅行，选择路径 [2,1,3] 。路径的价格总和为 5 + 2 + 3 = 10 。
所有旅行的价格总和为 6 + 7 + 10 = 23 。可以证明，23 是可以实现的最小答案。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/03/16/diagram3.png)

```
输入：n = 2, edges = [[0,1]], price = [2,2], trips = [[0,0]]
输出：1
解释：
上图表示将节点 0 视为根之后的树结构。第一个图表示初始树，第二个图表示选择节点 0 并使其价格减半后的树。 
第 1 次旅行，选择路径 [0] 。路径的价格总和为 1 。 
所有旅行的价格总和为 1 。可以证明，1 是可以实现的最小答案。
```

<strong>提示：</strong>

- `1 <= n <= 50`

- `edges.length == n - 1`

- `0 <= a<sub>i</sub>, b<sub>i</sub><= n - 1`

- `edges` 表示一棵有效的树

- `price.length == n`

- `price[i]` 是一个偶数

- `1 <= price[i] <= 1000`

- `1 <= trips.length <= 100`

- `0 <= start<sub>i</sub>, end<sub>i</sub><= n - 1`

## 二、思考过程

先抓住题目的对象与目标：**最小化旅行的价格总和**。它被标记为「树、深度优先搜索、图、数组」，难度为「困难」。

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
    def minimumTotalPrice(self, n: int, edges: List[List[int]], price: List[int], trips: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        cnt = [0] * n
        for s, t in trips:
            par = [-1] * n
            par[s] = s
            q = [s]
            for u in q:
                if u == t:
                    break
                for v in adj[u]:
                    if par[v] == -1:
                        par[v] = u
                        q.append(v)
            u = t
            while u != s:
                cnt[u] += 1
                u = par[u]
            cnt[s] += 1
        par = [-1] * n
        par[0] = -2
        order = [0]
        for u in order:
            for v in adj[u]:
                if par[v] == -1:
                    par[v] = u
                    order.append(v)
        dp0 = [0] * n
        dp1 = [0] * n
        for u in reversed(order):
            a = 2 * price[u] * cnt[u]
            b = price[u] * cnt[u]
            for v in adj[u]:
                if par[v] == u:
                    a += min(dp0[v], dp1[v])
                    b += dp0[v]
            dp0[u] = a
            dp1[u] = b
        return min(dp0[0], dp1[0]) // 2

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 10 处循环；首个循环在第 4 行：`adj = [[] for _ in range(n)]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 44 行 `return min(dp0[0], dp1[0]) // 2` |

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
    A["读题：最小化旅行的价格总和"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

