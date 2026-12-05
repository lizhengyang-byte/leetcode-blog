---
title: "2258. 逃离火灾"
problem_id: "2258"
slug: "escape-the-spreading-fire"
difficulty: "困难"
category: "二分查找"
tags: ["广度优先搜索", "数组", "二分查找", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/escape-the-spreading-fire/"
generated: "2026-12-05"
---

# 2258. 逃离火灾

> **难度**：困难　**主题**：广度优先搜索 · 数组 · 二分查找 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/escape-the-spreading-fire/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始大小为 `m x n` 的二维整数数组 `grid` ，它表示一个网格图。每个格子为下面 3 个值之一：

- `0` 表示草地。

- `1` 表示着火的格子。

- `2` 表示一座墙，你跟火都不能通过这个格子。

一开始你在最左上角的格子 `(0, 0)` ，你想要到达最右下角的安全屋格子 `(m - 1, n - 1)` 。每一分钟，你可以移动到 <strong>相邻</strong> 的草地格子。每次你移动 <strong>之后</strong> ，着火的格子会扩散到所有不是墙的 <strong>相邻</strong> 格子。

请你返回你在初始位置可以停留的 <strong>最多</strong>分钟数，且停留完这段时间后你还能安全到达安全屋。如果无法实现，请你返回 `-1` 。如果不管你在初始位置停留多久，你 <strong>总是</strong> 能到达安全屋，请你返回 `10⁹` 。

注意，如果你到达安全屋后，火马上到了安全屋，这视为你能够安全到达安全屋。

如果两个格子有共同边，那么它们为 <strong>相邻</strong> 格子。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/03/10/ex1new.jpg)

```
输入：grid = [[0,2,0,0,0,0,0],[0,0,0,2,2,1,0],[0,2,0,0,1,2,0],[0,0,2,2,2,0,2],[0,0,0,0,0,0,0]]
输出：3
解释：上图展示了你在初始位置停留 3 分钟后的情形。
你仍然可以安全到达安全屋。
停留超过 3 分钟会让你无法安全到达安全屋。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/03/10/ex2new2.jpg)

```
输入：grid = [[0,0,0,0],[0,1,2,0],[0,2,0,0]]
输出：-1
解释：上图展示了你马上开始朝安全屋移动的情形。
火会蔓延到你可以移动的所有格子，所以无法安全到达安全屋。
所以返回 -1 。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/03/10/ex3new.jpg)

```
输入：grid = [[0,0,0],[2,2,0],[1,2,0]]
输出：1000000000
解释：上图展示了初始网格图。
注意，由于火被墙围了起来，所以无论如何你都能安全到达安全屋。
所以返回 109 。
```

<strong>提示：</strong>

- `m == grid.length`

- `n == grid[i].length`

- `2 <= m, n <= 300`

- `4 <= m * n <= 2 * 10⁴`

- `grid[i][j]` 是 `0` ，`1` 或者 `2` 。

- `grid[0][0] == grid[m - 1][n - 1] == 0`

## 二、思考过程

先抓住题目的对象与目标：**逃离火灾**。它被标记为「广度优先搜索、数组、二分查找、矩阵」，难度为「困难」。

第一层思考：答案空间具有单调性：若某个候选可行，则比它更保守的候选也可行（或反之）。于是不必逐项枚举，只需维护一个始终包含答案的区间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **二分查找**。形式化建模如下：

设候选域为有序集合 $A$，谓词 $P:A\to\lbrace 0,1\rbrace$ 单调：$P(x)=1\Rightarrow P(y)=1\ (y\ge x)$。二分维护区间 $[L,R]$，并保持“答案始终在区间内”的不变量：
$$L\le x^{*}<R,\qquad mid=\left\lfloor\frac{L+R}{2}\right\rfloor.$$
每轮排除一半，区间长度满足 $R-L\le 2^{-t}(R_0-L_0)$，故至多 $O(\log n)$ 轮。

![二分查找结构示意图](../assets/diagrams/binary.svg)

*图：区间折半：每轮排除一半候选。*

## 四、算法设计

1. 确定单调谓词
2. 设定闭/半开区间
3. 循环折半并保持不变量
4. 返回边界答案

## 五、代码实现

```python3

from collections import deque

class Solution:
    def maximumMinutes(self, grid: List[List[str]]) -> int:
        m = len(grid)
        n = len(grid[0])
        INF = 10 ** 18
        fire = [[INF] * n for _ in range(m)]
        q = deque()
        for i in range(m):
            row = grid[i]
            for j in range(n):
                if row[j] == 1:
                    fire[i][j] = 0
                    q.append((i, j))
        dirs = ((1, 0), (-1, 0), (0, 1), (0, -1))
        while q:
            i, j = q.popleft()
            t = fire[i][j] + 1
            for di, dj in dirs:
                x = i + di
                y = j + dj
                if 0 <= x < m and 0 <= y < n and grid[x][y] != 2 and fire[x][y] == INF:
                    fire[x][y] = t
                    q.append((x, y))
        if fire[0][0] == 0:
            return -1
        dest = (m - 1, n - 1)

        def ok(wait):
            if wait >= fire[0][0]:
                return False
            dist = [[-1] * n for _ in range(m)]
            dist[0][0] = wait
            qq = deque([(0, 0)])
            while qq:
                i, j = qq.popleft()
                d = dist[i][j] + 1
                for di, dj in dirs:
                    x = i + di
                    y = j + dj
                    if 0 <= x < m and 0 <= y < n and grid[x][y] != 2 and dist[x][y] < 0:
                        f = fire[x][y]
                        if (x, y) == dest:
                            if d <= f:
                                dist[x][y] = d
                                qq.append((x, y))
                        elif d < f:
                            dist[x][y] = d
                            qq.append((x, y))
            return dist[m - 1][n - 1] >= 0

        if not ok(0):
            return -1
        lo, hi = 0, 10 ** 9
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if ok(mid):
                lo = mid
            else:
                hi = mid - 1
        return lo

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 9 处循环；首个循环在第 9 行：`fire = [[INF] * n for _ in range(m)]` |
| 分支 | 11 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；队列控制搜索顺序 |
| 返回 | 第 28 行 `return -1`；第 33 行 `return False` |

代码的骨架是“维护 二分查找 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

不变量：答案始终位于当前区间。折半时被排除的一半不可能含答案，归纳得区间收敛到唯一答案。

## 八、复杂度分析

- **时间**：O(log n) 量级（每次把候选区间折半）
- **空间**：O(1) 或 O(log n)（取决于是否保留辅助数组）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 区间取闭还是半开
- `mid` 是否可能死循环
- 谓词等号边界

## 十、算法地图

```mermaid
flowchart LR
    A["读题：逃离火灾"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

