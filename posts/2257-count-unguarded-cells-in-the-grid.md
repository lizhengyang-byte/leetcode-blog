---
title: "2257. 统计网格图中没有被保卫的格子数"
problem_id: "2257"
slug: "count-unguarded-cells-in-the-grid"
difficulty: "中等"
category: "矩阵与网格"
tags: ["数组", "矩阵", "模拟"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-unguarded-cells-in-the-grid/"
generated: "2026-12-05"
---

# 2257. 统计网格图中没有被保卫的格子数

> **难度**：中等　**主题**：数组 · 矩阵 · 模拟　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-unguarded-cells-in-the-grid/)

## 一、题意与约束

给你两个整数 `m` 和 `n` 表示一个下标从<strong>0</strong> 开始的 `m x n` 网格图。同时给你两个二维整数数组 `guards` 和 `walls` ，其中 `guards[i] = [row<sub>i</sub>, col<sub>i</sub>]` 且 `walls[j] = [row<sub>j</sub>, col<sub>j</sub>]` ，分别表示第 `i` 个警卫和第 `j` 座墙所在的位置。

一个警卫能看到 4 个坐标轴方向（即东、南、西、北）的 <strong>所有</strong> 格子，除非他们被一座墙或者另外一个警卫 <strong>挡住</strong> 了视线。如果一个格子能被 <strong>至少</strong> 一个警卫看到，那么我们说这个格子被 <strong>保卫</strong> 了。

请你返回空格子中，有多少个格子是 <strong>没被保卫</strong> 的。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/03/10/example1drawio2.png)

```
输入：m = 4, n = 6, guards = [[0,0],[1,1],[2,3]], walls = [[0,1],[2,2],[1,4]]
输出：7
解释：上图中，被保卫和没有被保卫的格子分别用红色和绿色表示。
总共有 7 个没有被保卫的格子，所以我们返回 7 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/03/10/example2drawio.png)

```
输入：m = 3, n = 3, guards = [[1,1]], walls = [[0,1],[1,0],[2,1],[1,2]]
输出：4
解释：上图中，没有被保卫的格子用绿色表示。
总共有 4 个没有被保卫的格子，所以我们返回 4 。
```

<strong>提示：</strong>

- `1 <= m, n <= 10⁵`

- `2 <= m * n <= 10⁵`

- `1 <= guards.length, walls.length <= 5 * 10⁴`

- `2 <= guards.length + walls.length <= m * n`

- `guards[i].length == walls[j].length == 2`

- `0 <= row<sub>i</sub>, row<sub>j</sub>< m`

- `0 <= col<sub>i</sub>, col<sub>j</sub>< n`

- `guards` 和 `walls` 中所有位置 <strong>互不相同</strong> 。

## 二、思考过程

先抓住题目的对象与目标：**统计网格图中没有被保卫的格子数**。它被标记为「数组、矩阵、模拟」，难度为「中等」。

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
    def countUnguarded(self, m, n, guards, walls):
        g = [[0] * n for _ in range(m)]
        for r, c in guards:
            g[r][c] = 1
        for r, c in walls:
            g[r][c] = 2
        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        for gr, gc in guards:
            for dr, dc in dirs:
                r, c = gr + dr, gc + dc
                while 0 <= r < m and 0 <= c < n and g[r][c] not in (1, 2):
                    g[r][c] = 3
                    r += dr
                    c += dc
        return sum(1 for row in g for x in row if x == 0)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 3 行：`g = [[0] * n for _ in range(m)]` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 16 行 `return sum(1 for row in g for x in row if x == 0)` |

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
    A["读题：统计网格图中没有被保卫的格子数"] --> B["抽象：矩阵与网格"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **矩阵与网格** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

