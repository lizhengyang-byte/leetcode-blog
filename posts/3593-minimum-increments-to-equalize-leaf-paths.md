---
title: "3593. 使叶子路径成本相等的最小增量"
problem_id: "3593"
slug: "minimum-increments-to-equalize-leaf-paths"
difficulty: "中等"
category: "动态规划"
tags: ["树", "深度优先搜索", "数组", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-increments-to-equalize-leaf-paths/"
generated: "2026-12-05"
---

# 3593. 使叶子路径成本相等的最小增量

> **难度**：中等　**主题**：树 · 深度优先搜索 · 数组 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-increments-to-equalize-leaf-paths/)

## 一、题意与约束

给你一个整数 `n`，以及一个无向树，该树以节点 0 为根节点，包含 `n` 个节点，节点编号从 0 到 `n - 1`。这棵树由一个长度为 `n - 1` 的二维数组 `edges` 表示，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>]` 表示节点 `u<sub>i</sub>` 和节点 `v<sub>i</sub>` 之间存在一条边。

每个节点 `i` 都有一个关联的成本 `cost[i]`，表示经过该节点的成本。

<strong>路径得分</strong>定义为路径上所有节点成本的总和。

你的目标是通过给任意数量的节点 <strong>增加</strong>成本（可以增加任意非负值），使得所有从根节点到叶子节点的路径得分 <strong>相等</strong>。

返回需要增加成本的节点数的 <strong>最小值</strong>。

<strong>示例 1：</strong>

<strong>输入：</strong> n = 3, edges = [[0,1],[0,2]], cost = [2,1,3]

<strong>输出：</strong> 1

<strong>解释：</strong>

![题面示意图](https://pic.leetcode.cn/1750474560-QqQFdh-screenshot-2025-05-28-at-134018.png)

树中有两条从根到叶子的路径：

- 路径 `0 → 1` 的得分为 `2 + 1 = 3`。

- 路径 `0 → 2` 的得分为 `2 + 3 = 5`。

为了使所有路径的得分都等于 5，可以将节点 1 的成本增加 2。

仅需增加一个节点的成本，因此输出为 1。

<strong>示例 2：</strong>

<strong>输入：</strong> n = 3, edges = [[0,1],[1,2]], cost = [5,1,4]

<strong>输出：</strong> 0

<strong>解释：</strong>

![题面示意图](https://pic.leetcode.cn/1750474560-MhjFRU-screenshot-2025-05-28-at-134249.png)

树中只有一条从根到叶子的路径：

- 路径 `0 → 1 → 2` 的得分为 `5 + 1 + 4 = 10`。

由于只有一条路径，所有路径的得分天然相等，因此输出为 0。

<strong>示例 3：</strong>

<strong>输入：</strong> n = 5, edges = [[0,4],[0,1],[1,2],[1,3]], cost = [3,4,1,1,7]

<strong>输出：</strong> 1

<strong>解释：</strong>

![题面示意图](https://pic.leetcode.cn/1750474560-iuUALZ-screenshot-2025-05-28-at-135704.png)

树中有三条从根到叶子的路径：

- 路径 `0 → 4` 的得分为 `3 + 7 = 10`。

- 路径 `0 → 1 → 2` 的得分为 `3 + 4 + 1 = 8`。

- 路径 `0 → 1 → 3` 的得分为 `3 + 4 + 1 = 8`。

为了使所有路径的得分都等于 10，可以将节点 1 的成本增加 2。 因此输出为 1。

<strong>提示：</strong>

- `2 <= n <= 10⁵`

- `edges.length == n - 1`

- `edges[i] == [u<sub>i</sub>, v<sub>i</sub>]`

- `0 <= u<sub>i</sub>, v<sub>i</sub>< n`

- `cost.length == n`

- `1 <= cost[i] <= 10⁹`

- 输入保证 `edges` 表示一棵合法的树。

## 二、思考过程

先抓住题目的对象与目标：**使叶子路径成本相等的最小增量**。它被标记为「树、深度优先搜索、数组、动态规划」，难度为「中等」。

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
from typing import List

class Solution:
    def minIncrease(self, n: int, edges: List[List[int]], cost: List[int]) -> int:
        g = [[] for _ in range(n)]
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)
        ans = 0

        def dfs(x, fa):
            nonlocal ans
            maxS = 0
            cnt = 0
            ch = 0
            for y in g[x]:
                if y == fa:
                    continue
                ch += 1
                mx = dfs(y, x)
                if mx > maxS:
                    maxS = mx
                    cnt = 1
                elif mx == maxS:
                    cnt += 1
            ans += ch - cnt
            return maxS + cost[x]

        dfs(0, -1)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 5 行：`g = [[] for _ in range(n)]` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 搜索函数展开状态空间 |
| 返回 | 第 27 行 `return maxS + cost[x]`；第 30 行 `return ans` |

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
    A["读题：使叶子路径成本相等的最小增量"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

