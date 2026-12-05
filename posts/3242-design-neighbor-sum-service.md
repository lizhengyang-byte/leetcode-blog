---
title: "3242. 设计相邻元素求和服务"
problem_id: "3242"
slug: "design-neighbor-sum-service"
difficulty: "简单"
category: "哈希表"
tags: ["设计", "数组", "哈希表", "矩阵", "模拟"]
language: "Python 3"
source: "https://leetcode.cn/problems/design-neighbor-sum-service/"
generated: "2026-12-05"
---

# 3242. 设计相邻元素求和服务

> **难度**：简单　**主题**：设计 · 数组 · 哈希表 · 矩阵 · 模拟　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/design-neighbor-sum-service/)

## 一、题意与约束

给你一个 `n x n` 的二维数组 `grid`，它包含范围 `[0, n²- 1]` 内的<strong>不重复</strong>元素。

实现 `neighborSum` 类：

- `neighborSum(int [][]grid)` 初始化对象。

- `int adjacentSum(int value)` 返回在 `grid` 中与 `value` 相邻的元素之<strong>和</strong>，相邻指的是与 `value` 在上、左、右或下的元素。

- `int diagonalSum(int value)` 返回在 `grid` 中与 `value` 对角线相邻的元素之<strong>和</strong>，对角线相邻指的是与 `value` 在左上、右上、左下或右下的元素。

![题面示意图](https://assets.leetcode.com/uploads/2024/06/24/design.png)

<strong>示例 1：</strong>

<strong>输入：</strong>

["neighborSum", "adjacentSum", "adjacentSum", "diagonalSum", "diagonalSum"]

[[[[0, 1, 2], [3, 4, 5], [6, 7, 8]]], [1], [4], [4], [8]]

<strong>输出：</strong> [null, 6, 16, 16, 4]

<strong>解释：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/06/24/designexample0.png)

</strong>

- 1 的相邻元素是 0、2 和 4。

- 4 的相邻元素是 1、3、5 和 7。

- 4 的对角线相邻元素是 0、2、6 和 8。

- 8 的对角线相邻元素是 4。

<strong>示例 2：</strong>

<strong>输入：</strong>

["neighborSum", "adjacentSum", "diagonalSum"]

[[[[1, 2, 0, 3], [4, 7, 15, 6], [8, 9, 10, 11], [12, 13, 14, 5]]], [15], [9]]

<strong>输出：</strong> [null, 23, 45]

<strong>解释：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/06/24/designexample2.png)

</strong>

- 15 的相邻元素是 0、10、7 和 6。

- 9 的对角线相邻元素是 4、12、14 和 15。

<strong>提示：</strong>

- `3 <= n == grid.length == grid[0].length <= 10`

- `0 <= grid[i][j] <= n²- 1`

- 所有 `grid[i][j]` 值均不重复。

- `adjacentSum` 和 `diagonalSum` 中的 `value` 均在范围 `[0, n²- 1]` 内。

- 最多会调用 `adjacentSum` 和 `diagonalSum` 总共 `2 * n²` 次。

## 二、思考过程

先抓住题目的对象与目标：**设计相邻元素求和服务**。它被标记为「设计、数组、哈希表、矩阵」，难度为「简单」。

第一层思考：需要频繁回答“这个值出现过吗/出现几次/上次在哪里”。哈希表把查询从线性比较降为期望常数时间，用空间换时间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **哈希表**。形式化建模如下：

把值域 $U$ 映射到桶数组 $B[0..m-1]$：
$$h:U\to\lbrace 0,\ldots,m-1\rbrace.$$
理想均匀假设下，单次查找的期望代价为 $O(1+\alpha)$，其中 $\alpha=n/m$ 为装载因子。若用链地址法，桶内比较次数服从参数很小的分布。

![哈希表结构示意图](../assets/diagrams/hash.svg)

*图：桶与链地址法：键经哈希进入桶，冲突串成链。*

## 四、算法设计

1. 选择键与值
2. 边扫描边插入/查询
3. 命中时更新答案
4. 处理重复键

## 五、代码实现

```python3
class NeighborSum:
    def __init__(self, grid):
        self.grid = grid
        self.pos = {}
        for i, row in enumerate(grid):
            for j, v in enumerate(row):
                self.pos[v] = (i, j)

    def adjacentSum(self, value):
        i, j = self.pos[value]
        m, n = len(self.grid), len(self.grid[0])
        s = 0
        for di, dj in ((-1,0),(1,0),(0,-1),(0,1)):
            ni, nj = i+di, j+dj
            if 0 <= ni < m and 0 <= nj < n:
                s += self.grid[ni][nj]
        return s

    def diagonalSum(self, value):
        i, j = self.pos[value]
        m, n = len(self.grid), len(self.grid[0])
        s = 0
        for di, dj in ((-1,-1),(-1,1),(1,-1),(1,1)):
            ni, nj = i+di, j+dj
            if 0 <= ni < m and 0 <= nj < n:
                s += self.grid[ni][nj]
        return s

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 5 行：`for i, row in enumerate(grid):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 17 行 `return s`；第 27 行 `return s` |

代码的骨架是“维护 哈希表 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

每个键经同一哈希函数落入唯一桶；插入与查询访问同一桶，故能找回全部同键记录。

## 八、复杂度分析

- **时间**：期望 O(n)，最坏 O(n²)（哈希退化时）
- **空间**：O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 键是否存在与键值为 0 的区分
- 重复元素计数
- 哈希冲突与最坏复杂度

## 十、算法地图

```mermaid
flowchart LR
    A["读题：设计相邻元素求和服务"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

