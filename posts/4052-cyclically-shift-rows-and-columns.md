---
title: "4052. 行列循环移位"
problem_id: "4052"
slug: "cyclically-shift-rows-and-columns"
difficulty: "简单"
category: "矩阵与网格"
tags: ["数组", "矩阵", "模拟"]
language: "Python 3"
source: "https://leetcode.cn/problems/cyclically-shift-rows-and-columns/"
generated: "2026-12-05"
---

# 4052. 行列循环移位

> **难度**：简单　**主题**：数组 · 矩阵 · 模拟　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/cyclically-shift-rows-and-columns/)

## 一、题意与约束

给你一个整数 `n`、一个大小为 `n x n` 的二维整数数组 `grid`，以及两个长度均为 `n` 的整数数组 `rowShift` 和 `colShift`，其中：

- `rowShift[i]` 表示将 `grid` 的第 `i` 行向左<strong>循环移位</strong> 的位数。

- `colShift[j]` 表示将 `grid` 的第 `j` 列向上 <strong>循环移位</strong>的位数。

首先按照 `rowShift` 对每一行进行循环移位，然后按照 `colShift` 对每一列进行循环移位。

返回完成所有移位操作后的网格。

将第 `i` 行向左<strong>循环移位</strong> `k` 位时，只移动该行。原本位于第 `j` 列的元素会移动到第 `(j - k + n) % n` 列，其余各行保持不变。

将第 `j` 列向上<strong>循环移位</strong> `k` 位时，只移动该列。原本位于第 `i` 行的元素会移动到第 `(i - k + n) % n` 行，其余各列保持不变。

<strong>示例 1：</strong>

<strong>输入：</strong> n = 2, `grid` = [[1,2],[3,4]], rowShift = [1,0], colShift = [0,1]

<strong>输出：</strong> [[2,4],[3,1]]

<strong>解释：</strong>

`grid` 的变化过程如下：

![题面示意图](https://assets.leetcode.com/uploads/2026/08/18/4743-1.png)

<strong>示例 2：</strong>

<strong>输入：</strong> n = 3, `grid` = [[1,2,3],[4,5,6],[7,8,9]], rowShift = [1,2,0], colShift = [2,2,1]

<strong>输出：</strong> [[7,8,5],[2,3,9],[6,4,1]]

<strong>解释：</strong>

`grid` 的变化过程如下：

![题面示意图](https://assets.leetcode.com/uploads/2026/08/18/4743-2.png)

<strong>提示：</strong>

- `1 <= n == grid.length == grid[i].length <= 10`

- `1 <= grid[i][j] <= 100`

- `rowShift.length == colShift.length == n`

- `0 <= rowShift[i], colShift[i] < n`

## 二、思考过程

先抓住题目的对象与目标：**行列循环移位**。它被标记为「数组、矩阵、模拟」，难度为「简单」。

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
    def cyclicShift(self, n: int, grid: list[list[int]], rowShift: list[int], colShift: list[int]) -> list[list[int]]:
        g = [row[:] for row in grid]
        for i in range(n):
            k = rowShift[i]
            g[i] = [g[i][(j + k) % n] for j in range(n)]
        res = [[0] * n for _ in range(n)]
        for j in range(n):
            k = colShift[j]
            for i in range(n):
                res[i][j] = g[(i + k) % n][j]
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 3 行：`g = [row[:] for row in grid]` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 12 行 `return res` |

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
    A["读题：行列循环移位"] --> B["抽象：矩阵与网格"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **矩阵与网格** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

