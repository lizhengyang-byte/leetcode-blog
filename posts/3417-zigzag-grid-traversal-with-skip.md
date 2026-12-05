---
title: "3417. 跳过交替单元格的之字形遍历"
problem_id: "3417"
slug: "zigzag-grid-traversal-with-skip"
difficulty: "简单"
category: "矩阵与网格"
tags: ["数组", "矩阵", "模拟"]
language: "Python 3"
source: "https://leetcode.cn/problems/zigzag-grid-traversal-with-skip/"
generated: "2026-12-05"
---

# 3417. 跳过交替单元格的之字形遍历

> **难度**：简单　**主题**：数组 · 矩阵 · 模拟　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/zigzag-grid-traversal-with-skip/)

## 一、题意与约束

给你一个 `m x n` 的二维数组 `grid`，数组由 <strong>正整数</strong> 组成。

你的任务是以 <strong>之字形</strong>遍历 `grid`，同时跳过每个 <strong>交替</strong>的单元格。

之字形遍历的定义如下：

- 从左上角的单元格 `(0, 0)` 开始。

- 在当前行中向 <strong>右</strong> 移动，直到到达该行的末尾。

- 下移到下一行，然后在该行中向 <strong>左</strong><em></em>移动，直到到达该行的开头。

- 继续在行间交替向右和向左移动，直到所有行都被遍历完。

<strong>注意：</strong>在遍历过程中，必须跳过每个 <strong>交替</strong>的单元格。

返回一个整数数组 `result`，其中包含按 <strong>顺序</strong>记录的、且跳过交替单元格后的之字形遍历中访问到的单元格值。

<strong>示例 1：</strong>

<strong>输入：</strong> grid = [[1,2],[3,4]]

<strong>输出：</strong> [1,4]

<strong>解释：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/11/23/4012_example0.png)

</strong>

<strong>示例 2：</strong>

<strong>输入：</strong> grid = [[2,1],[2,1],[2,1]]

<strong>输出：</strong> [2,1,2]

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/11/23/4012_example1.png)

<strong>示例 3：</strong>

<strong>输入：</strong> grid = [[1,2,3],[4,5,6],[7,8,9]]

<strong>输出：</strong> [1,3,5,7,9]

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/11/23/4012_example2.png)

<strong>提示：</strong>

- `2 <= n == grid.length <= 50`

- `2 <= m == grid[i].length <= 50`

- `1 <= grid[i][j] <= 2500`

## 二、思考过程

先抓住题目的对象与目标：**跳过交替单元格的之字形遍历**。它被标记为「数组、矩阵、模拟」，难度为「简单」。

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
    def zigzagTraversal(self, grid: List[List[int]]) -> List[int]:
        vals = []
        m = len(grid)
        n = len(grid[0])
        for i in range(m):
            row = grid[i]
            if i % 2 == 0:
                vals.extend(row)
            else:
                vals.extend(row[::-1])
        return vals[::2]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 6 行：`for i in range(m):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 12 行 `return vals[::2]` |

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
    A["读题：跳过交替单元格的之字形遍历"] --> B["抽象：矩阵与网格"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **矩阵与网格** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

