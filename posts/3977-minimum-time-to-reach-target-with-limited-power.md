---
title: "3977. 有限电量到达目标节点的最少时间"
problem_id: "3977"
slug: "minimum-time-to-reach-target-with-limited-power"
difficulty: "困难"
category: "动态规划"
tags: ["图", "数组", "动态规划", "最短路", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-time-to-reach-target-with-limited-power/"
generated: "2026-12-05"
---

# 3977. 有限电量到达目标节点的最少时间

> **难度**：困难　**主题**：图 · 数组 · 动态规划 · 最短路 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-time-to-reach-target-with-limited-power/)

## 一、题意与约束

给你一个有 `n` 个节点的 <strong>有向</strong>加权图，节点编号从 0 到 `n - 1`。

该图由一个二维整数数组 `edges` 表示，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, t<sub>i</sub>]` 表示一条从节点 `u<sub>i</sub>` 到节点 `v<sub>i</sub>` 的有向边，通过该边需要花费 `t<sub>i</sub>` 秒。

同时给你一个整数 `power` 表示初始可用电量，以及一个长度为 `n` 的整数数组 `cost`，其中 `cost[u]` 表示从节点 `u` 通过 <strong>任意</strong>一条 <strong>出</strong>边转发信号所需的电量。

给你两个整数 `source` 和 `target`。

信号在时间 0 从 `source` 出发，拥有 `power` 单位的电量，并遵循以下规则：

- 只有当剩余电量 <strong>至少</strong>为 `cost[u]` 时，信号才能遍历从节点 `u` 出发的有向边。

- 信号到达一个节点时不消耗任何电量，除非它稍后通过另一条边离开该节点。

- 当信号从节点 `u` 转发时，剩余电量将 <strong>减少</strong> `cost[u]` 个单位。

- 遍历一条边 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, t<sub>i</sub>]` 会使总时间 <strong>增加</strong> `t<sub>i</sub>` 秒。

返回一个大小为 2 的整数数组 `answer`，其中：

- `answer[0]` 是信号到达节点 `target` 所需的 <strong>最小</strong>时间。

- `answer[1]` 是所有实现 `answer[0]` 的路径中 <strong>最大</strong>的剩余电量。

如果信号无法到达 `target`，则返回 `[-1, -1]`。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2026/02/09/g1.png)

<strong>输入：</strong> n = 5, edges = [[0,1,1],[1,4,1],[0,2,1],[2,3,1],[3,4,1]], power = 4, cost = [2,3,1,1,1], source = 0, target = 4

<strong>输出：</strong> [3,0]

<strong>解释：</strong>

- 信号从节点 0 出发，拥有 4 个单位的电量。

- 路径 `0 -> 1 -> 4` 无效，因为离开节点 0 后，信号剩余 2 个单位的电量，这小于 `cost[1] = 3`。

- 有效路径 `0 -> 2 -> 3 -> 4` 总共花费时间为 3。

- 沿着这条路径消耗的总电量为 `cost[0] + cost[2] + cost[3] = 4`，剩余电量为 0。

- 因此，答案为 `[3, 0]`。

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2026/02/09/g22.png)

<strong>输入：</strong> n = 3, edges = [[0,1,2],[1,2,2],[2,0,2]], power = 3, cost = [1,1,1], source = 1, target = 1

<strong>输出：</strong> [0,3]

<strong>解释：</strong>

- 由于 `source` 和 `target` 是同一个节点，不需要通过任何节点。

- 因此，花费的最小总时间为 0，并且不消耗电量。

- 因此，答案为 `[0, 3]`。

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2026/02/09/g23.png)

<strong>输入：</strong> n = 4, edges = [[0,1,3],[2,3,4]], power = 3, cost = [1,1,1,1], source = 0, target = 3

<strong>输出：</strong> [-1,-1]

<strong>解释：</strong>

没有从 `source` 到 `target` 的有效路径，因此返回 `[-1, -1]`。

<strong>提示：</strong>

- `1 <= n <= 1000`

- `0 <= edges.length <= 1000​​​​​​​`

- `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, t<sub>i</sub>]`

- `0 <= u<sub>i</sub>, v<sub>i</sub>​​​​​​​ <= n - 1`

- `1 <= t<sub>i</sub><= 10⁹`

- `1 <= power <= 1000`

- `cost.length == n`

- `1 <= cost[i] <= 2000`

- `0 <= source, target <= n - 1​​​​​​​`​​​​​​​

## 二、思考过程

先抓住题目的对象与目标：**有限电量到达目标节点的最少时间**。它被标记为「图、数组、动态规划、最短路」，难度为「困难」。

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
    def minTimeMaxPower(self, n: int, edges: list[list[int]], power: int, cost: list[int], source: int, target: int) -> list[int]:
        adj = [[] for _ in range(n)]
        for u, v, t in edges:
            adj[u].append((v, t))
        INF = float('inf')
        dist = [[INF] * n for _ in range(power + 1)]
        dist[power][source] = 0
        for p in range(power, -1, -1):
            du = dist[p]
            for u in range(n):
                d = du[u]
                if d == INF:
                    continue
                cp = cost[u]
                if p < cp:
                    continue
                nrow = dist[p - cp]
                for v, t in adj[u]:
                    nd = d + t
                    if nd < nrow[v]:
                        nrow[v] = nd
        best = None
        bp = -1
        for p in range(power + 1):
            d = dist[p][target]
            if d < INF:
                if best is None or d < best or (d == best and p > bp):
                    best = d
                    bp = p
        if best is None:
            return [-1, -1]
        return [best, bp]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 4 行：`adj = [[] for _ in range(n)]` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 33 行 `return [-1, -1]`；第 34 行 `return [best, bp]` |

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
    A["读题：有限电量到达目标节点的最少时间"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

