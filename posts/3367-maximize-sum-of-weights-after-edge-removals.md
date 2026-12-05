---
title: "3367. 移除边之后的权重最大和"
problem_id: "3367"
slug: "maximize-sum-of-weights-after-edge-removals"
difficulty: "困难"
category: "动态规划"
tags: ["树", "深度优先搜索", "动态规划", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximize-sum-of-weights-after-edge-removals/"
generated: "2026-12-05"
---

# 3367. 移除边之后的权重最大和

> **难度**：困难　**主题**：树 · 深度优先搜索 · 动态规划 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximize-sum-of-weights-after-edge-removals/)

## 一、题意与约束

存在一棵具有 `n` 个节点的<strong>无向</strong>树，节点编号为 `0` 到 `n - 1`。给你一个长度为 `n - 1` 的二维整数数组 `edges`，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, w<sub>i</sub>]` 表示在树中节点 `u<sub>i</sub>` 和 `v<sub>i</sub>` 之间有一条权重为 `w<sub>i</sub>` 的边。

你的任务是移除零条或多条边，使得：

- 每个节点与<strong>至多</strong> `k` 个其他节点有边直接相连，其中 `k` 是给定的输入。

- 剩余边的权重之和 <strong>最大化</strong>。

返回在进行必要的移除后，剩余边的权重的 <strong>最大</strong>可能和。

<strong>示例 1：</strong>

<strong>输入：</strong> edges = [[0,1,4],[0,2,2],[2,3,12],[2,4,6]], k = 2

<strong>输出：</strong> 22

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/10/30/test1drawio.png)

- 节点 2 与其他 3 个节点相连。我们移除边 `[0, 2, 2]`，确保没有节点与超过 `k = 2` 个节点相连。

- 权重之和为 22，无法获得更大的和。因此，答案是 22。

<strong>示例 2：</strong>

<strong>输入：</strong> edges = [[0,1,5],[1,2,10],[0,3,15],[3,4,20],[3,5,5],[0,6,10]], k = 3

<strong>输出：</strong> 65

<strong>解释：</strong>

- 由于没有节点与超过 `k = 3` 个节点相连，我们不移除任何边。

- 权重之和为 65。因此，答案是 65。

<strong>提示：</strong>

- `2 <= n <= 10⁵`

- `1 <= k <= n - 1`

- `edges.length == n - 1`

- `edges[i].length == 3`

- `0 <= edges[i][0] <= n - 1`

- `0 <= edges[i][1] <= n - 1`

- `1 <= edges[i][2] <= 10⁶`

- 输入保证 `edges` 形成一棵有效的树。

## 二、思考过程

先抓住题目的对象与目标：**移除边之后的权重最大和**。它被标记为「树、深度优先搜索、动态规划、排序」，难度为「困难」。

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
import sys
class Solution:
    def maximizeSumOfWeights(self, edges: List[List[int]], k: int) -> int:
        n = len(edges) + 1
        adj = [[] for _ in range(n)]
        for u, v, w in edges:
            adj[u].append((v, w))
            adj[v].append((u, w))
        parent = [-1] * n
        order = [0]
        pw = [0] * n
        for v in order:
            for u, w in adj[v]:
                if u != parent[v]:
                    parent[u] = v
                    pw[u] = w
                    order.append(u)
        f0 = [0] * n
        f1 = [0] * n
        for v in reversed(order):
            gains = []
            base = 0
            for u, w in adj[v]:
                if parent[u] == v:
                    base += f0[u]
                    gains.append(f1[u] + w - f0[u])
            gains.sort(reverse=True)
            top = [g for g in gains if g > 0]
            f0[v] = base + sum(top[:k])
            f1[v] = base + sum(top[:max(k - 1, 0)])
        return f0[0]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 5 行：`adj = [[] for _ in range(n)]` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 31 行 `return f0[0]` |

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
    A["读题：移除边之后的权重最大和"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

