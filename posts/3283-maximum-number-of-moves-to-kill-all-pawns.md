---
title: "3283. 吃掉所有兵需要的最多移动次数"
problem_id: "3283"
slug: "maximum-number-of-moves-to-kill-all-pawns"
difficulty: "困难"
category: "回溯与搜索"
tags: ["位运算", "广度优先搜索", "数组", "数学", "位掩码", "博弈论"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-number-of-moves-to-kill-all-pawns/"
generated: "2026-12-04"
---

# 3283. 吃掉所有兵需要的最多移动次数

> **难度**：困难　**主题**：位运算 · 广度优先搜索 · 数组 · 数学 · 位掩码 · 博弈论　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-number-of-moves-to-kill-all-pawns/)

## 一、题意与约束

给你一个 `50 x 50` 的国际象棋棋盘，棋盘上有 <strong>一个</strong> 马和一些兵。给你两个整数 `kx` 和 `ky` ，其中 `(kx, ky)` 表示马所在的位置，同时还有一个二维数组 `positions` ，其中 `positions[i] = [x<sub>i</sub>, y<sub>i</sub>]` 表示第 `i` 个兵在棋盘上的位置。

Alice 和 Bob 玩一个回合制游戏，Alice 先手。玩家的一次操作中，可以执行以下操作：

- 玩家选择一个仍然在棋盘上的兵，然后移动马，通过 <strong>最少</strong> 的 <strong>步数</strong> 吃掉这个兵。<strong>注意</strong> ，玩家可以选择 <strong>任意</strong> 一个兵，<strong>不一定</strong> 要选择从马的位置出发 <strong>最少</strong> 移动步数的兵。

- 在马吃兵的过程中，马 <strong>可能</strong> 会经过一些其他兵的位置，但这些兵 <strong>不会</strong> 被吃掉。<strong>只有</strong> 选中的兵在这个回合中被吃掉。

Alice 的目标是 <strong>最大化</strong> 两名玩家的 <strong>总</strong> 移动次数，直到棋盘上不再存在兵，而 Bob 的目标是 <strong>最小化</strong> 总移动次数。

假设两名玩家都采用 <strong>最优</strong> 策略，请你返回可以达到的 <strong>最大</strong> 总移动次数。

在一次 <strong>移动</strong> 中，如下图所示，马有 8 个可以移动到的位置，每个移动位置都是沿着坐标轴的一个方向前进 2 格，然后沿着垂直的方向前进 1 格。

![题面示意图](https://assets.leetcode.com/uploads/2024/08/01/chess_knight.jpg)

<strong>示例 1：</strong>

<strong>输入：</strong>kx = 1, ky = 1, positions = [[0,0]]

<strong>输出：</strong>4

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/08/16/gif3.gif)

马需要移动 4 步吃掉 `(0, 0)` 处的兵。

<strong>示例 2：</strong>

<strong>输入：</strong>kx = 0, ky = 2, positions = [[1,1],[2,2],[3,3]]

<strong>输出：</strong>8

<strong>解释：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/08/16/gif4.gif)

</strong>

- Alice 选择 `(2, 2)` 处的兵，移动马吃掉它需要 2 步：`(0, 2) -> (1, 4) -> (2, 2)` 。

- Bob 选择 `(3, 3)` 处的兵，移动马吃掉它需要 2 步：`(2, 2) -> (4, 1) -> (3, 3)` 。

- Alice 选择 `(1, 1)` 处的兵，移动马吃掉它需要 4 步：`(3, 3) -> (4, 1) -> (2, 2) -> (0, 3) -> (1, 1)` 。

<strong>示例 3：</strong>

<strong>输入：</strong>kx = 0, ky = 0, positions = [[1,2],[2,4]]

<strong>输出：</strong>3

<strong>解释：</strong>

- Alice 选择 `(2, 4)` 处的兵，移动马吃掉它需要 2 步：`(0, 0) -> (1, 2) -> (2, 4)` 。注意，`(1, 2)` 处的兵不会被吃掉。

- Bob 选择 `(1, 2)` 处的兵，移动马吃掉它需要 1 步：`(2, 4) -> (1, 2)` 。

<strong>提示：</strong>

- `0 <= kx, ky <= 49`

- `1 <= positions.length <= 15`

- `positions[i].length == 2`

- `0 <= positions[i][0], positions[i][1] <= 49`

- `positions[i]` 两两互不相同。

- 输入保证对于所有 `0 <= i < positions.length` ，都有 `positions[i] != [kx, ky]` 。

## 二、思考过程

先抓住题目的对象与目标：**吃掉所有兵需要的最多移动次数**。它被标记为「位运算、广度优先搜索、数组、数学」，难度为「困难」。

第一层思考：把解空间看成一棵决策树：每层做一个选择，进入下一层，失败则撤销选择。剪枝的本质是提前证明某个分支不可能产生更优解。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **回溯与搜索**。形式化建模如下：

解空间是一棵决策树，根为空选择，深度为决策步数。搜索复杂度为
$$O\left(\sum_{d=0}^{D} b_d\right),$$
其中 $b_d$ 是第 $d$ 层有效分支数。剪枝通过证明“该子树不可能优于当前界”来减少 $b_d$。

![回溯与搜索结构示意图](../assets/diagrams/backtrack.svg)

*图：决策树：进入分支、失败撤销、剪枝提前否定。*

## 四、算法设计

1. 确定每层决策
2. 尝试候选并递归
3. 失败撤销
4. 达到目标更新答案/剪枝

## 五、代码实现

```python3
from typing import List
from functools import lru_cache
from collections import deque

class Solution:
    def maxMoves(self, kx: int, ky: int, positions: List[List[int]]) -> int:
        n = len(positions)
        pts = [(kx, ky)] + [(x, y) for x, y in positions]
        N = 50
        dist = [[0] * (n + 1) for _ in range(n + 1)]
        moves = ((1, 2), (2, 1), (-1, 2), (-2, 1), (1, -2), (2, -1), (-1, -2), (-2, -1))
        for s in range(n + 1):
            d = [[-1] * N for _ in range(N)]
            sx, sy = pts[s]
            d[sx][sy] = 0
            q = deque([(sx, sy)])
            while q:
                x, y = q.popleft()
                for dx, dy in moves:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < N and 0 <= ny < N and d[nx][ny] < 0:
                        d[nx][ny] = d[x][y] + 1
                        q.append((nx, ny))
            for t in range(n + 1):
                dist[s][t] = d[pts[t][0]][pts[t][1]]
        full = (1 << n) - 1

        @lru_cache(None)
        def dp(mask, cur):
            if mask == 0:
                return 0
            captured = n - mask.bit_count()
            alice = (captured % 2 == 0)
            best = -1 if alice else 10**9
            m = mask
            while m:
                b = m & -m
                p = b.bit_length() - 1
                v = dist[cur][p + 1] + dp(mask ^ b, p + 1)
                if alice:
                    if v > best:
                        best = v
                else:
                    if v < best:
                        best = v
                m ^= b
            return best

        return dp(full, 0)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 5 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 8 行：`pts = [(kx, ky)] + [(x, y) for x, y in positions]` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；队列控制搜索顺序 |
| 返回 | 第 31 行 `return 0`；第 47 行 `return best` |

代码的骨架是“维护 回溯与搜索 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

搜索树覆盖全部决策组合；撤销操作恢复现场，保证不同分支互不污染；剪枝只删除可证明不优的分支。

## 八、复杂度分析

- **时间**：O(搜索树节点数)，最坏指数级；需靠剪枝控制
- **空间**：O(递归深度) 及状态存储

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 撤销是否完整
- 重复分支剪枝
- 递归终止条件

## 十、算法地图

```mermaid
flowchart LR
    A["读题：吃掉所有兵需要的最多移动次数"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

