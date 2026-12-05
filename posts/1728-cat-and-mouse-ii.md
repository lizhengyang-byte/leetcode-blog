---
title: "1728. 猫和老鼠 II"
problem_id: "1728"
slug: "cat-and-mouse-ii"
difficulty: "困难"
category: "动态规划"
tags: ["图", "拓扑排序", "记忆化", "Minimax", "数组", "数学", "动态规划", "博弈论", "矩阵", "零和博弈"]
language: "Python 3"
source: "https://leetcode.cn/problems/cat-and-mouse-ii/"
generated: "2026-12-05"
---

# 1728. 猫和老鼠 II

> **难度**：困难　**主题**：图 · 拓扑排序 · 记忆化 · Minimax · 数组 · 数学 · 动态规划 · 博弈论　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/cat-and-mouse-ii/)

## 一、题意与约束

一只猫和一只老鼠在玩一个叫做猫和老鼠的游戏。

它们所处的环境设定是一个 `rows x cols` 的方格 `grid` ，其中每个格子可能是一堵墙、一块地板、一位玩家（猫或者老鼠）或者食物。

- 玩家由字符 `'C'` （代表猫）和 `'M'` （代表老鼠）表示。

- 地板由字符 `'.'` 表示，玩家可以通过这个格子。

- 墙用字符 `'#'` 表示，玩家不能通过这个格子。

- 食物用字符 `'F'` 表示，玩家可以通过这个格子。

- 字符 `'C'` ， `'M'` 和 `'F'` 在 `grid` 中都只会出现一次。

猫和老鼠按照如下规则移动：

- 老鼠 <strong>先移动</strong> ，然后两名玩家轮流移动。

- 每一次操作时，猫和老鼠可以跳到上下左右四个方向之一的格子，他们不能跳过墙也不能跳出 `grid` 。

- `catJump` 和 `mouseJump` 是猫和老鼠分别跳一次能到达的最远距离，它们也可以跳小于最大距离的长度。

- 它们可以停留在原地。

- 老鼠可以跳跃过猫的位置。

游戏有 4 种方式会结束：

- 如果猫跟老鼠处在相同的位置，那么猫获胜。

- 如果猫先到达食物，那么猫获胜。

- 如果老鼠先到达食物，那么老鼠获胜。

- 如果老鼠不能在 1000 次操作以内到达食物，那么猫获胜。

给你 `rows x cols` 的矩阵 `grid` 和两个整数 `catJump` 和 `mouseJump` ，双方都采取最优策略，如果老鼠获胜，那么请你返回 `true` ，否则返回 `false` 。

<strong>示例 1：</strong>

<strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2021/01/17/sample_111_1955.png)

</strong>

```
输入：grid = ["####F","#C...","M...."], catJump = 1, mouseJump = 2
输出：true
解释：猫无法抓到老鼠，也没法比老鼠先到达食物。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2021/01/17/sample_2_1955.png)

```
输入：grid = ["M.C...F"], catJump = 1, mouseJump = 4
输出：true
```

<strong>示例 3：</strong>

```
输入：grid = ["M.C...F"], catJump = 1, mouseJump = 3
输出：false
```

<strong>示例 4：</strong>

```
输入：grid = ["C...#","...#F","....#","M...."], catJump = 2, mouseJump = 5
输出：false
```

<strong>示例 5：</strong>

```
输入：grid = [".M...","..#..","#..#.","C#.#.","...#F"], catJump = 3, mouseJump = 1
输出：true
```

<strong>提示：</strong>

- `rows == grid.length`

- `cols = grid[i].length`

- `1 <= rows, cols <= 8`

- `grid[i][j]` 只包含字符 `'C'` ，`'M'` ，`'F'` ，`'.'` 和 `'#'` 。

- `grid` 中只包含一个 `'C'` ，`'M'` 和 `'F'` 。

- `1 <= catJump, mouseJump <= 8`

## 二、思考过程

先抓住题目的对象与目标：**猫和老鼠 II**。它被标记为「图、拓扑排序、记忆化、Minimax」，难度为「困难」。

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
import heapq

class Solution:
    def canMouseWin(self, grid: List[str], catJump: int, mouseJump: int) -> bool:
        R, C = len(grid), len(grid[0])
        cells = []
        idx = {}
        for i in range(R):
            for j in range(C):
                if grid[i][j] != '#':
                    idx[(i, j)] = len(cells)
                    cells.append((i, j))
                    if grid[i][j] == 'M': M = len(cells) - 1
                    elif grid[i][j] == 'C': CT = len(cells) - 1
                    elif grid[i][j] == 'F': F = len(cells) - 1
        K = len(cells); S = K * K * 2
        dirs = ((1,0),(-1,0),(0,1),(0,-1))

        def moves(p, jump):
            i, j = cells[p]
            out = [p]
            for di, dj in dirs:
                for d in range(1, jump + 1):
                    ni, nj = i + di*d, j + dj*d
                    if not (0 <= ni < R and 0 <= nj < C) or grid[ni][nj] == '#':
                        break
                    out.append(idx[(ni, nj)])
            return out

        succ = [[] for _ in range(S)]
        pre = [[] for _ in range(S)]
        for m in range(K):
            for c in range(K):
                for t in range(2):
                    s = ((m * K + c) << 1) | t
                    if m == F or c == F or c == m:
                        continue
                    if t == 0:
                        ns = [((mm * K + c) << 1) | 1 for mm in moves(m, mouseJump)]
                    else:
                        ns = [((m * K + cc) << 1) | 0 for cc in moves(c, catJump)]
                    succ[s] = ns
                    for v in ns:
                        pre[v].append(s)

        INF = 10**9
        val = [INF] * S
        rem = [0] * S
        mx = [0] * S
        heap = []
        for m in range(K):
            for c in range(K):
                for t in range(2):
                    s = ((m * K + c) << 1) | t
                    if m == F:
                        val[s] = 0
                        heap.append((0, s))
                    elif c == F or c == m:
                        pass
                    else:
                        rem[s] = len(succ[s])
        heapq.heapify(heap)
        while heap:
            d, s = heapq.heappop(heap)
            if d != val[s]:
                continue
            for p in pre[s]:
                if val[p] != INF:
                    continue
                if p & 1 == 0:  # mouse to move, existential
                    val[p] = d + 1
                    heapq.heappush(heap, (d + 1, p))
                else:  # cat to move, universal
                    if d > mx[p]:
                        mx[p] = d
                    rem[p] -= 1
                    if rem[p] == 0:
                        val[p] = mx[p] + 1
                        heapq.heappush(heap, (val[p], p))
        start = (M * K + CT) << 1
        return val[start] <= 1000

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 17 处循环；首个循环在第 9 行：`for i in range(R):` |
| 分支 | 17 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引；堆维护候选顺序 |
| 返回 | 第 29 行 `return out`；第 82 行 `return val[start] <= 1000` |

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
    A["读题：猫和老鼠 II"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

