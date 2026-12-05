---
title: "2556. 二进制矩阵中翻转最多一次使路径不连通"
problem_id: "2556"
slug: "disconnect-path-in-a-binary-matrix-by-at-most-one-flip"
difficulty: "中等"
category: "动态规划"
tags: ["深度优先搜索", "广度优先搜索", "数组", "动态规划", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/disconnect-path-in-a-binary-matrix-by-at-most-one-flip/"
generated: "2026-12-05"
---

# 2556. 二进制矩阵中翻转最多一次使路径不连通

> **难度**：中等　**主题**：深度优先搜索 · 广度优先搜索 · 数组 · 动态规划 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/disconnect-path-in-a-binary-matrix-by-at-most-one-flip/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始的 `m x n` <strong>二进制</strong> 矩阵 `grid` 。你可以从一个格子 `(row, col)` 移动到格子 `(row + 1, col)` 或者 `(row, col + 1)` ，前提是前往的格子值为 `1` 。如果从 `(0, 0)` 到 `(m - 1, n - 1)` 没有任何路径，我们称该矩阵是 <strong>不连通</strong> 的。

你可以翻转 <strong>最多一个</strong> 格子的值（也可以不翻转）。你 <strong>不能翻转</strong> 格子 `(0, 0)` 和 `(m - 1, n - 1)` 。

如果可以使矩阵不连通，请你返回 `true` ，否则返回<em></em>`false`<em></em>。

<strong>注意</strong> ，翻转一个格子的值，可以使它的值从 `0` 变 `1` ，或从 `1` 变 `0` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/12/07/yetgrid2drawio.png)

```
输入：grid = [[1,1,1],[1,0,0],[1,1,1]]
输出：true
解释：按照上图所示我们翻转蓝色格子里的值，翻转后从 (0, 0) 到 (2, 2) 没有路径。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/12/07/yetgrid3drawio.png)

```
输入：grid = [[1,1,1],[1,0,1],[1,1,1]]
输出：false
解释：无法翻转至多一个格子，使 (0, 0) 到 (2, 2) 没有路径。
```

<strong>提示：</strong>

- `m == grid.length`

- `n == grid[i].length`

- `1 <= m, n <= 1000`

- `1 <= m * n <= 10⁵`

- `grid[0][0] == grid[m - 1][n - 1] == 1`

## 二、思考过程

先抓住题目的对象与目标：**二进制矩阵中翻转最多一次使路径不连通**。它被标记为「深度优先搜索、广度优先搜索、数组、动态规划」，难度为「中等」。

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
    def isPossibleToCutPath(self, grid: List[List[int]]) -> bool:
        m = len(grid)
        n = len(grid[0])

        def dfs():
            stack = [(0, 0)]
            seen = {(0, 0)}
            parent = {}
            while stack:
                r, c = stack.pop()
                if r == m - 1 and c == n - 1:
                    path = []
                    x = (r, c)
                    while x is not None:
                        path.append(x)
                        x = parent.get(x)
                    return path
                for dr, dc in ((1, 0), (0, 1)):
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1 and (nr, nc) not in seen:
                        seen.add((nr, nc))
                        parent[(nr, nc)] = (r, c)
                        stack.append((nr, nc))
            return None

        path = dfs()
        if not path:
            return True
        for r, c in path:
            if (r, c) != (0, 0) and (r, c) != (m - 1, n - 1):
                grid[r][c] = 0
        return dfs() is None

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 10 行：`while stack:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；搜索函数展开状态空间；栈保存待处理状态 |
| 返回 | 第 18 行 `return path`；第 25 行 `return None` |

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
    A["读题：二进制矩阵中翻转最多一次使路径不连通"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

