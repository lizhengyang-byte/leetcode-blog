---
title: "3933. 矩阵中的局部最大值 II"
problem_id: "3933"
slug: "largest-local-values-in-a-matrix-ii"
difficulty: "中等"
category: "矩阵与网格"
tags: ["数组", "矩阵", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/largest-local-values-in-a-matrix-ii/"
generated: "2026-12-04"
---

# 3933. 矩阵中的局部最大值 II

> **难度**：中等　**主题**：数组 · 矩阵 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/largest-local-values-in-a-matrix-ii/)

## 一、题意与约束

给你一个 `n x m` 的整数矩阵 `matrix` ，所有元素均为非负整数。

一个 <strong>非零</strong> 单元格 `(row, col)` 会按如下方式检查其附近的单元格：

- 令 `x = matrix[row][col]` 。

- 考虑在 `(row, col)` 的 `x` 行和 `x` 列范围内的每个单元格。

- 忽略矩阵外的单元格。

- 忽略行距离和列距离都恰好等于 `x` 的 单元格。

如果单元格 `(row, col)` 是 <strong>非零</strong> 的，并且所有考虑的单元格中没有一个值 <strong>大于</strong> `x` ，那么该单元格就是一个 <strong>局部最大值</strong> 。

返回一个整数，表示 `matrix` 中 <strong>局部最大值</strong> 的数量。

<strong>示例 1：</strong>

<strong>输入：</strong> matrix = [[0,0,0,0,0,0,0],[0,0,0,0,0,0,0],[0,0,0,0,0,0,0],[0,0,0,2,0,0,0],[0,0,0,0,0,0,0],[0,0,0,0,0,0,0],[0,0,0,0,0,0,0]]

<strong>输出：</strong> 1

![题面示意图](https://assets.leetcode.com/uploads/2026/05/13/chatgpt-image-may-14-2026-01_53_19-am.png)

​​​​​​​​​​​​​​

<strong>解释：</strong>

- 对于非零单元格 `(3, 3)` ，`x = matrix[3][3] = 2` 。

- 高亮的单元格是在 `(3, 3)` 的 `x` 行和 `x` 列范围内被考虑的单元格。

- 行距离和列距离都等于 `x = 2` 的四个单元格被忽略。

- 没有一个被考虑的单元格的值大于 2 ，因此 `(3, 3)` 是一个局部最大值。

- 没有其他非零单元格，所以答案是 1 。

<strong>示例 2：</strong>

<strong>输入：</strong> matrix = [[1,2],[3,4]]

<strong>输出：</strong> 1

<strong>解释：</strong>

只有值为 4 的单元格是局部最大值。其他每个非零单元格都考虑到了一个具有更大值的单元格。

<strong>示例 3：</strong>

<strong>输入：</strong> matrix = [[1,0,1],[0,1,0],[1,0,1]]

<strong>输出：</strong> 5

<strong>解释：</strong>

- 对于值为 1 的单元格，考虑的单元格是其自身及其在矩阵内的 4 个方向上相邻的单元格。

- 这五个值为 1 的单元格中，每一个都只考虑到值为 0 或 1 的单元格，所以这五个单元格都是局部最大值。

<strong>示例 4：</strong>

<strong>输入：</strong> matrix = [[1,1],[1,1]]

<strong>输出：</strong> 4

<strong>解释：</strong>

所有单元格都具有相同的值。因此，没有任何一个单元格会考虑到具有更大值的其他单元格，所以所有 4 个单元格都是局部最大值。

<strong>提示：</strong>

- `1 <= n == matrix.length <= 200`

- `1 <= m == matrix[i].length <= 200`

- `0 <= matrix[i][j] <= 200`

## 二、思考过程

先抓住题目的对象与目标：**矩阵中的局部最大值 II**。它被标记为「数组、矩阵、前缀和」，难度为「中等」。

第一层思考：网格是隐式图：每个格子是顶点，上下左右是边。方向数组把邻居枚举标准化，访问标记防止重复。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **矩阵与网格**。形式化建模如下：

网格 $G$ 的顶点为 $(i,j)$，边连接四邻域：
$$(i,j)\sim(i\pm1,j),\quad(i,j)\sim(i,j\pm1).$$
对每个格子做常数次转移，总代价 $O(mn)$；方向数组把邻居枚举写成统一形式。

![矩阵与网格结构示意图](../assets/diagrams/matrix.svg)

*图：网格是隐式图，方向数组枚举四邻。*

## 四、算法设计

1. 定义方向数组
2. 遍历每个格子
3. 向合法邻居转移
4. 汇总目标格

## 五、代码实现

```python3
class Solution:
    def countLocalMaximums(self, matrix: list[list[int]]) -> int:
        n = len(matrix)
        m = len(matrix[0])
        fw = [[0] * (m + 1) for _ in range(n + 1)]

        def upd(i, j):
            x = i + 1
            while x <= n:
                y = j + 1
                while y <= m:
                    fw[x][y] += 1
                    y += y & -y
                x += x & -x

        def pref(i, j):
            s = 0
            x = i + 1
            while x > 0:
                y = j + 1
                while y > 0:
                    s += fw[x][y]
                    y -= y & -y
                x -= x & -x
            return s

        def rect(r1, c1, r2, c2):
            return pref(r2, c2) - pref(r1 - 1, c2) - pref(r2, c1 - 1) + pref(r1 - 1, c1 - 1)

        buckets = {}
        for i in range(n):
            for j in range(m):
                v = matrix[i][j]
                if v:
                    buckets.setdefault(v, []).append((i, j))

        res = 0
        for x in sorted(buckets.keys(), reverse=True):
            pending = []
            for i, j in buckets[x]:
                r1, r2 = max(0, i - x), min(n - 1, i + x)
                c1, c2 = max(0, j - x), min(m - 1, j + x)
                cnt = rect(r1, c1, r2, c2)
                for py in (i - x, i + x):
                    for px in (j - x, j + x):
                        if 0 <= py < n and 0 <= px < m and matrix[py][px] > x:
                            cnt -= 1
                if cnt == 0:
                    res += 1
                pending.append((i, j))
            for i, j in pending:
                upd(i, j)
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 12 处循环；首个循环在第 5 行：`fw = [[0] * (m + 1) for _ in range(n + 1)]` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 25 行 `return s`；第 28 行 `return pref(r2, c2) - pref(r1 - 1, c2) - pref(r2, c1 - 1) + pref` |

代码的骨架是“维护 矩阵与网格 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

每个格子只由邻居转移一次，访问标记保证不重复；按拓扑顺序（行优先或 BFS 层）递推不漏状态。

## 八、复杂度分析

- **时间**：O(mn)（每个格子常数次访问）
- **空间**：O(mn) 或 O(1)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 边界越界
- 起点/终点是否为障碍
- 重复访问

## 十、算法地图

```mermaid
flowchart LR
    A["读题：矩阵中的局部最大值 II"] --> B["抽象：矩阵与网格"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **矩阵与网格** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。


## 十二、深读：从会写到写对

这道题适合作为 **矩阵与网格** 的迁移训练。深读要把网格写成图：点集 $V$ 是格子，边集 $E$ 是相邻关系。BFS 的最短步数来自边权为 1；若有权重，需换 Dijkstra。方向数组的顺序不影响正确性，但会影响常数与调试可读性。

把当前解法拆成三层：

1. **表示层**：输入被压缩成什么状态？状态必须足够小，且能区分不同答案。
2. **转移层**：每一步只改变常数个状态；若一次改变太多，说明状态定义还不够抽象。
3. **证明层**：用「初始成立 → 转移保持 → 终止给出答案」三段式检查，而不是只靠样例。

进一步追问：如果数据规模扩大十倍，当前最昂贵的操作是什么？能否用预处理、单调性、空间换时间或在线维护把它压掉？把答案写进代码注释，下一篇同类题就能直接复用这套骨架。
