---
title: "2536. 子矩阵元素加 1"
problem_id: "2536"
slug: "increment-submatrices-by-one"
difficulty: "中等"
category: "矩阵与网格"
tags: ["数组", "矩阵", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/increment-submatrices-by-one/"
generated: "2026-12-04"
---

# 2536. 子矩阵元素加 1

> **难度**：中等　**主题**：数组 · 矩阵 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/increment-submatrices-by-one/)

## 一、题意与约束

给你一个正整数 `n` ，表示最初有一个 `n x n` 、下标从 <strong>0</strong> 开始的整数矩阵 `mat` ，矩阵中填满了 0 。

另给你一个二维整数数组 `query` 。针对每个查询 `query[i] = [row1<sub>i</sub>, col1<sub>i</sub>, row2<sub>i</sub>, col2<sub>i</sub>]` ，请你执行下述操作：

- 找出 <strong>左上角</strong> 为 `(row1<sub>i</sub>, col1<sub>i</sub>)` 且 <strong>右下角</strong> 为 `(row2<sub>i</sub>, col2<sub>i</sub>)` 的子矩阵，将子矩阵中的 <strong>每个元素</strong> 加 `1` 。也就是给所有满足 `row1<sub>i</sub><= x <= row2<sub>i</sub>` 和 `col1<sub>i</sub><= y <= col2<sub>i</sub>` 的 `mat[x][y]` 加 `1` 。

返回执行完所有操作后得到的矩阵 `mat` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/11/24/p2example11.png)

```
输入：n = 3, queries = [[1,1,2,2],[0,0,1,1]]
输出：[[1,1,0],[1,2,1],[0,1,1]]
解释：上图所展示的分别是：初始矩阵、执行完第一个操作后的矩阵、执行完第二个操作后的矩阵。
- 第一个操作：将左上角为 (1, 1) 且右下角为 (2, 2) 的子矩阵中的每个元素加 1 。 
- 第二个操作：将左上角为 (0, 0) 且右下角为 (1, 1) 的子矩阵中的每个元素加 1 。 
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/11/24/p2example22.png)

```
输入：n = 2, queries = [[0,0,1,1]]
输出：[[1,1],[1,1]]
解释：上图所展示的分别是：初始矩阵、执行完第一个操作后的矩阵。 
- 第一个操作：将矩阵中的每个元素加 1 。
```

<strong>提示：</strong>

- `1 <= n <= 500`

- `1 <= queries.length <= 10⁴`

- `0 <= row1<sub>i</sub><= row2<sub>i</sub>< n`

- `0 <= col1<sub>i</sub><= col2<sub>i</sub>< n`

## 二、思考过程

先抓住题目的对象与目标：**子矩阵元素加 1**。它被标记为「数组、矩阵、前缀和」，难度为「中等」。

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
    def rangeAddQueries(self, n: int, queries: List[List[int]]) -> List[List[int]]:
        mat = [[0] * (n + 1) for _ in range(n + 1)]
        for r1, c1, r2, c2 in queries:
            mat[r1][c1] += 1
            mat[r2 + 1][c1] -= 1
            mat[r1][c2 + 1] -= 1
            mat[r2 + 1][c2 + 1] += 1
        for i in range(n):
            for j in range(1, n):
                mat[i][j] += mat[i][j - 1]
        for j in range(n):
            for i in range(1, n):
                mat[i][j] += mat[i - 1][j]
        return [row[:n] for row in mat[:n]]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 3 行：`mat = [[0] * (n + 1) for _ in range(n + 1)]` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 15 行 `return [row[:n] for row in mat[:n]]` |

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
    A["读题：子矩阵元素加 1"] --> B["抽象：矩阵与网格"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **矩阵与网格** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

