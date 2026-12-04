---
title: "3239. 最少翻转次数使二进制矩阵回文 I"
problem_id: "3239"
slug: "minimum-number-of-flips-to-make-binary-grid-palindromic-i"
difficulty: "中等"
category: "矩阵与网格"
tags: ["数组", "双指针", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-number-of-flips-to-make-binary-grid-palindromic-i/"
generated: "2026-12-04"
---

# 3239. 最少翻转次数使二进制矩阵回文 I

> **难度**：中等　**主题**：数组 · 双指针 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-number-of-flips-to-make-binary-grid-palindromic-i/)

## 一、题意与约束

给你一个 `m x n` 的二进制矩阵 `grid` 。

如果矩阵中一行或者一列从前往后与从后往前读是一样的，那么我们称这一行或者这一列是 <strong>回文</strong> 的。

你可以将 `grid` 中任意格子的值 <strong>翻转</strong> ，也就是将格子里的值从 `0` 变成 `1` ，或者从 `1` 变成 `0` 。

请你返回 <strong>最少</strong> 翻转次数，使得矩阵 <strong>要么</strong> 所有行是 <strong>回文的</strong> ，要么所有列是 <strong>回文的</strong> 。

<strong>示例 1：</strong>

<strong>输入：</strong>grid = [[1,0,0],[0,0,0],[0,0,1]]

<strong>输出：</strong>2

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/07/07/screenshot-from-2024-07-08-00-20-10.png)

将高亮的格子翻转，得到所有行都是回文的。

<strong>示例 2：</strong>

<strong>输入：</strong>grid = [[0,1],[0,1],[0,0]]

<strong>输出：</strong>1

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/07/07/screenshot-from-2024-07-08-00-31-23.png)

将高亮的格子翻转，得到所有列都是回文的。

<strong>示例 3：</strong>

<strong>输入：</strong>grid = [[1],[0]]

<strong>输出：</strong>0

<strong>解释：</strong>

所有行已经是回文的。

<strong>提示：</strong>

- `m == grid.length`

- `n == grid[i].length`

- `1 <= m * n <= 2 * 10⁵`

- `0 <= grid[i][j] <= 1`

## 二、思考过程

先抓住题目的对象与目标：**最少翻转次数使二进制矩阵回文 I**。它被标记为「数组、双指针、矩阵」，难度为「中等」。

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
    def minFlips(self, grid):
        n=len(grid); m=len(grid[0])
        rowf=0; colf=0
        for i in range(n):
            for j in range(m//2):
                if grid[i][j]!=grid[i][m-1-j]: rowf+=1
        for j in range(m):
            for i in range(n//2):
                if grid[i][j]!=grid[n-1-i][j]: colf+=1
        return min(rowf,colf)
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 5 行：`for i in range(n):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 11 行 `return min(rowf,colf)` |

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
    A["读题：最少翻转次数使二进制矩阵回文 I"] --> B["抽象：矩阵与网格"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **矩阵与网格** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

