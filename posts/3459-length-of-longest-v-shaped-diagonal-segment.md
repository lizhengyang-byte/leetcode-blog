---
title: "3459. 最长 V 形对角线段的长度"
problem_id: "3459"
slug: "length-of-longest-v-shaped-diagonal-segment"
difficulty: "困难"
category: "动态规划"
tags: ["记忆化", "数组", "动态规划", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/length-of-longest-v-shaped-diagonal-segment/"
generated: "2026-12-05"
---

# 3459. 最长 V 形对角线段的长度

> **难度**：困难　**主题**：记忆化 · 数组 · 动态规划 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/length-of-longest-v-shaped-diagonal-segment/)

## 一、题意与约束

给你一个大小为 `n x m` 的二维整数矩阵 `grid`，其中每个元素的值为 `0`、`1` 或 `2`。

<strong>V 形对角线段</strong> 定义如下：

- 线段从 `1` 开始。

- 后续元素按照以下无限序列的模式排列：`2, 0, 2, 0, ...`。

- 该线段：

- 起始于某个对角方向（左上到右下、右下到左上、右上到左下或左下到右上）。

- 沿着相同的对角方向继续，保持 <strong>序列模式</strong>。

- 在保持 <strong>序列模式</strong>的前提下，最多允许 <strong>一次顺时针 90 度转向</strong>另一个对角方向。

![题面示意图](https://pic.leetcode.cn/1739609732-jHpPma-length_of_longest3.jpg)

返回最长的 <strong>V 形对角线段</strong>的 <strong>长度</strong>。如果不存在有效的线段，则返回 0。

<strong>示例 1：</strong>

<strong>输入：</strong> grid = [[2,2,1,2,2],[2,0,2,2,0],[2,0,1,1,0],[1,0,2,2,2],[2,0,0,2,2]]

<strong>输出：</strong> 5

<strong>解释：</strong>

![题面示意图](https://pic.leetcode.cn/1739609768-rhePxN-matrix_1-2.jpg)

最长的 V 形对角线段长度为 5，路径如下：`(0,2) → (1,3) → (2,4)`，在 `(2,4)` 处进行 <strong>顺时针 90 度转向</strong>，继续路径为 `(3,3) → (4,2)`。

<strong>示例 2：</strong>

<strong>输入：</strong> grid = [[2,2,2,2,2],[2,0,2,2,0],[2,0,1,1,0],[1,0,2,2,2],[2,0,0,2,2]]

<strong>输出：</strong> 4

<strong>解释：</strong>

![题面示意图](https://pic.leetcode.cn/1739609774-nYJElV-matrix_2.jpg)

最长的 V 形对角线段长度为 4，路径如下：`(2,3) → (3,2)`，在 `(3,2)` 处进行 <strong>顺时针 90 度转向</strong>，继续路径为 `(2,1) → (1,0)`。

<strong>示例 3：</strong>

<strong>输入：</strong> grid = [[1,2,2,2,2],[2,2,2,2,0],[2,0,0,0,0],[0,0,2,2,2],[2,0,0,2,0]]

<strong>输出：</strong> 5

<strong>解释：</strong>

![题面示意图](https://pic.leetcode.cn/1739609780-tlkdUW-matrix_3.jpg)

最长的 V 形对角线段长度为 5，路径如下：`(0,0) → (1,1) → (2,2) → (3,3) → (4,4)`。

<strong>示例 4：</strong>

<strong>输入：</strong> grid = [[1]]

<strong>输出：</strong> 1

<strong>解释：</strong>

最长的 V 形对角线段长度为 1，路径如下：`(0,0)`。

<strong>提示：</strong>

- `n == grid.length`

- `m == grid[i].length`

- `1 <= n, m <= 500`

- `grid[i][j]` 的值为 `0`、`1` 或 `2`。

## 二、思考过程

先抓住题目的对象与目标：**最长 V 形对角线段的长度**。它被标记为「记忆化、数组、动态规划、矩阵」，难度为「困难」。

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
from array import array

class Solution:
    def lenOfVDiagonal(self, grid: List[List[int]]) -> int:
        n = len(grid); m = len(grid[0]); N = n * m
        dirs = ((1, 1), (1, -1), (-1, -1), (-1, 1))
        exp = (1, 2, 0)
        nxtp = (1, 2, 1)
        B = []
        for d, (di, dj) in enumerate(dirs):
            arrs = [array('H', [0]) * N for _ in range(3)]
            irange = range(n - 1, -1, -1) if di == 1 else range(n)
            jrange = range(m - 1, -1, -1) if dj == 1 else range(m)
            for i in irange:
                for j in jrange:
                    idx = i * m + j
                    ni, nj = i + di, j + dj
                    ok = 0 <= ni < n and 0 <= nj < m
                    for p in range(3):
                        if grid[i][j] == exp[p]:
                            arrs[p][idx] = 1 + (arrs[nxtp[p]][ni * m + nj] if ok else 0)
            B.append(arrs)
        T = []
        for d, (di, dj) in enumerate(dirs):
            arrs = [array('H', [0]) * N for _ in range(3)]
            td = (d + 1) % 4
            irange = range(n - 1, -1, -1) if di == 1 else range(n)
            jrange = range(m - 1, -1, -1) if dj == 1 else range(m)
            for i in irange:
                for j in jrange:
                    idx = i * m + j
                    ni, nj = i + di, j + dj
                    ok = 0 <= ni < n and 0 <= nj < m
                    tdi, tdj = dirs[td]
                    ti, tj = i + tdi, j + tdj
                    tok = 0 <= ti < n and 0 <= tj < m
                    for p in range(3):
                        if grid[i][j] == exp[p]:
                            q = nxtp[p]
                            best = 0
                            if ok:
                                v = arrs[q][ni * m + nj]
                                if v > best: best = v
                                v = B[d][q][ni * m + nj]
                                if v > best: best = v
                            if tok:
                                v = B[td][q][ti * m + tj]
                                if v > best: best = v
                            arrs[p][idx] = 1 + best
            T.append(arrs)
        ans = 0
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    for d in range(4):
                        v = T[d][0][i * m + j]
                        if v > ans: ans = v
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 13 处循环；首个循环在第 11 行：`for d, (di, dj) in enumerate(dirs):` |
| 分支 | 14 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 59 行 `return ans` |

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
    A["读题：最长 V 形对角线段的长度"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

