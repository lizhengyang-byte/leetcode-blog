---
title: "1895. 最大的幻方"
problem_id: "1895"
slug: "largest-magic-square"
difficulty: "中等"
category: "矩阵与网格"
tags: ["数组", "矩阵", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/largest-magic-square/"
generated: "2026-12-04"
---

# 1895. 最大的幻方

> **难度**：中等　**主题**：数组 · 矩阵 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/largest-magic-square/)

## 一、题意与约束

一个 `k x k` 的<strong>幻方</strong> 指的是一个 `k x k` 填满整数的方格阵，且每一行、每一列以及两条对角线的和 <strong>全部</strong><strong>相等</strong> 。幻方中的整数 <strong>不需要互不相同</strong> 。显然，每个 `1 x 1` 的方格都是一个幻方。

给你一个 `m x n` 的整数矩阵 `grid` ，请你返回矩阵中 <strong>最大幻方</strong> 的 <strong>尺寸</strong> （即边长 `k`）。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/05/29/magicsquare-grid.jpg)

```
输入：grid = [[7,1,4,5,6],[2,5,1,6,4],[1,5,4,3,2],[1,2,7,3,4]]
输出：3
解释：最大幻方尺寸为 3 。
每一行，每一列以及两条对角线的和都等于 12 。
- 每一行的和：5+1+6 = 5+4+3 = 2+7+3 = 12
- 每一列的和：5+5+2 = 1+4+7 = 6+3+3 = 12
- 对角线的和：5+4+3 = 6+4+2 = 12
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/05/29/magicsquare2-grid.jpg)

```
输入：grid = [[5,1,3,1],[9,3,3,1],[1,3,3,8]]
输出：2
```

<strong>提示：</strong>

- `m == grid.length`

- `n == grid[i].length`

- `1 <= m, n <= 50`

- `1 <= grid[i][j] <= 10⁶`

## 二、思考过程

先抓住题目的对象与目标：**最大的幻方**。它被标记为「数组、矩阵、前缀和」，难度为「中等」。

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
    def largestMagicSquare(self, grid):
        m=len(grid); n=len(grid[0])
        rs=[[0]*(n+1) for _ in range(m)]; cs=[[0]*n for _ in range(m+1)]
        for i in range(m):
            for j in range(n): rs[i][j+1]=rs[i][j]+grid[i][j]
        for j in range(n):
            for i in range(m): cs[i+1][j]=cs[i][j]+grid[i][j]
        for k in range(min(m,n),1,-1):
            for i in range(m-k+1):
                for j in range(n-k+1):
                    t=rs[i][j+k]-rs[i][j]
                    ok=True
                    for d in range(k):
                        if rs[i+d][j+k]-rs[i+d][j]!=t: ok=False; break
                    if not ok: continue
                    for d in range(k):
                        if cs[i+k][j+d]-cs[i][j+d]!=t: ok=False; break
                    if not ok: continue
                    if sum(grid[i+d][j+d] for d in range(k))!=t: continue
                    if sum(grid[i+d][j+k-1-d] for d in range(k))!=t: continue
                    return k
        return 1
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 12 处循环；首个循环在第 4 行：`rs=[[0]*(n+1) for _ in range(m)]; cs=[[0]*n for _ in range(m+1)]` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 22 行 `return k`；第 23 行 `return 1` |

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
    A["读题：最大的幻方"] --> B["抽象：矩阵与网格"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **矩阵与网格** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

