---
title: "2858. 可以到达每一个节点的最少边反转次数"
problem_id: "2858"
slug: "minimum-edge-reversals-so-every-node-is-reachable"
difficulty: "困难"
category: "动态规划"
tags: ["深度优先搜索", "广度优先搜索", "图", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-edge-reversals-so-every-node-is-reachable/"
generated: "2026-12-05"
---

# 2858. 可以到达每一个节点的最少边反转次数

> **难度**：困难　**主题**：深度优先搜索 · 广度优先搜索 · 图 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-edge-reversals-so-every-node-is-reachable/)

## 一、题意与约束

给你一个 `n` 个点的 <strong>简单有向图</strong> （没有重复边的有向图），节点编号为 `0` 到 `n - 1` 。如果这些边是双向边，那么这个图形成一棵 <strong>树</strong> 。

给你一个整数 `n` 和一个 <strong>二维</strong> 整数数组 `edges` ，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>]` 表示从节点 `u<sub>i</sub>` 到节点 `v<sub>i</sub>` 有一条 <strong>有向边</strong> 。

<strong>边反转</strong> 指的是将一条边的方向反转，也就是说一条从节点 `u<sub>i</sub>` 到节点 `v<sub>i</sub>` 的边会变为一条从节点 `v<sub>i</sub>` 到节点 `u<sub>i</sub>` 的边。

对于范围 `[0, n - 1]` 中的每一个节点 `i` ，你的任务是分别 <strong>独立</strong> 计算 <strong>最少</strong> 需要多少次 <strong>边反转</strong> ，从节点 `i` 出发经过 <strong>一系列有向边</strong> ，可以到达所有的节点。

请你返回一个长度为 `n` 的整数数组<em></em>`answer`<em></em>，其中<em></em>`answer[i]`表示从节点 `i` 出发，可以到达所有节点的 <strong>最少边反转</strong> 次数。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/08/26/image-20230826221104-3.png)

```
输入：n = 4, edges = [[2,0],[2,1],[1,3]]
输出：[1,1,0,2]
解释：上图表示了与输入对应的简单有向图。
对于节点 0 ：反转 [2,0] ，从节点 0 出发可以到达所有节点。
所以 answer[0] = 1 。
对于节点 1 ：反转 [2,1] ，从节点 1 出发可以到达所有节点。
所以 answer[1] = 1 。
对于节点 2 ：不需要反转就可以从节点 2 出发到达所有节点。
所以 answer[2] = 0 。
对于节点 3 ：反转 [1,3] 和 [2,1] ，从节点 3 出发可以到达所有节点。
所以 answer[3] = 2 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/08/26/image-20230826225541-2.png)

```
输入：n = 3, edges = [[1,2],[2,0]]
输出：[2,0,1]
解释：上图表示了与输入对应的简单有向图。
对于节点 0 ：反转 [2,0] 和 [1,2] ，从节点 0 出发可以到达所有节点。
所以 answer[0] = 2 。
对于节点 1 ：不需要反转就可以从节点 2 出发到达所有节点。
所以 answer[1] = 0 。
对于节点 2 ：反转 [1,2] ，从节点 2 出发可以到达所有节点。
所以 answer[2] = 1 。
```

<strong>提示：</strong>

- `2 <= n <= 10⁵`

- `edges.length == n - 1`

- `edges[i].length == 2`

- `0 <= u<sub>i</sub>== edges[i][0] < n`

- `0 <= v<sub>i</sub>== edges[i][1] < n`

- `u<sub>i</sub>!= v<sub>i</sub>`

- 输入保证如果边是双向边，可以得到一棵树。

## 二、思考过程

先抓住题目的对象与目标：**可以到达每一个节点的最少边反转次数**。它被标记为「深度优先搜索、广度优先搜索、图、动态规划」，难度为「困难」。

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
    def minEdgeReversals(self, n: int, edges: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(n)]
        for a, b in edges:
            adj[a].append((b, 0))
            adj[b].append((a, 1))
        par = [-1] * n
        par[0] = -2
        order = [0]
        tot = 0
        for u in order:
            for v, t in adj[u]:
                if par[v] == -1:
                    par[v] = u
                    tot += t
                    order.append(v)
        ans = [0] * n
        ans[0] = tot
        for u in order:
            for v, t in adj[u]:
                if par[v] == u:
                    ans[v] = ans[u] + (1 if t == 0 else -1)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 4 行：`adj = [[] for _ in range(n)]` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 24 行 `return ans` |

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
    A["读题：可以到达每一个节点的最少边反转次数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

