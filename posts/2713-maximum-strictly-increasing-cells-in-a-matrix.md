---
title: "2713. 矩阵中严格递增的单元格数"
problem_id: "2713"
slug: "maximum-strictly-increasing-cells-in-a-matrix"
difficulty: "困难"
category: "动态规划"
tags: ["记忆化", "数组", "哈希表", "二分查找", "动态规划", "矩阵", "有序集合", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-strictly-increasing-cells-in-a-matrix/"
generated: "2026-12-05"
---

# 2713. 矩阵中严格递增的单元格数

> **难度**：困难　**主题**：记忆化 · 数组 · 哈希表 · 二分查找 · 动态规划 · 矩阵 · 有序集合 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-strictly-increasing-cells-in-a-matrix/)

## 一、题意与约束

给你一个下标从 <strong>1</strong> 开始、大小为 `m x n` 的整数矩阵 `mat`，你可以选择任一单元格作为 <strong>起始单元格</strong> 。

从起始单元格出发，你可以移动到 <strong>同一行或同一列</strong> 中的任何其他单元格，但前提是目标单元格的值<strong>严格大于</strong>当前单元格的值。

你可以多次重复这一过程，从一个单元格移动到另一个单元格，直到无法再进行任何移动。

请你找出从某个单元开始访问矩阵所能访问的 <strong>单元格的最大数量</strong> 。

返回一个表示可访问单元格最大数量的整数。

<strong>示例 1：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/04/23/diag1drawio.png)

</strong>

```
输入：mat = [[3,1],[3,4]]
输出：2
解释：上图展示了从第 1 行、第 2 列的单元格开始，可以访问 2 个单元格。可以证明，无论从哪个单元格开始，最多只能访问 2 个单元格，因此答案是 2 。 
```

<strong>示例 2：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/04/23/diag3drawio.png)

</strong>

```
输入：mat = [[1,1],[1,1]]
输出：1
解释：由于目标单元格必须严格大于当前单元格，在本示例中只能访问 1 个单元格。 
```

<strong>示例 3：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/04/23/diag4drawio.png)

</strong>

```
输入：mat = [[3,1,6],[-9,5,7]]
输出：4
解释：上图展示了从第 2 行、第 1 列的单元格开始，可以访问 4 个单元格。可以证明，无论从哪个单元格开始，最多只能访问 4 个单元格，因此答案是 4 。 
```

<strong>提示：</strong>

- `m == mat.length`

- `n == mat[i].length`

- `1 <= m, n <= 10⁵`

- `1 <= m * n <= 10⁵`

- `-10⁵<= mat[i][j] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**矩阵中严格递增的单元格数**。它被标记为「记忆化、数组、哈希表、二分查找」，难度为「困难」。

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
    def maxIncreasingCells(self, mat: List[List[int]]) -> int:
        m, n = len(mat), len(mat[0])
        cells = {}
        for i in range(m):
            for j in range(n):
                v = mat[i][j]
                if v in cells:
                    cells[v].append((i, j))
                else:
                    cells[v] = [(i, j)]
        rowMax = [0] * m
        colMax = [0] * n
        ans = 0
        for v in sorted(cells.keys()):
            group = cells[v]
            tmp = []
            for i, j in group:
                d = rowMax[i] if rowMax[i] > colMax[j] else colMax[j]
                d += 1
                tmp.append((i, j, d))
                if d > ans:
                    ans = d
            for i, j, d in tmp:
                if d > rowMax[i]:
                    rowMax[i] = d
                if d > colMax[j]:
                    colMax[j] = d
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 6 行：`for i in range(m):` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 30 行 `return ans` |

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
    A["读题：矩阵中严格递增的单元格数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

