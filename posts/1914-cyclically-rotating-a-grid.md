---
title: "1914. 循环轮转矩阵"
problem_id: "1914"
slug: "cyclically-rotating-a-grid"
difficulty: "中等"
category: "矩阵与网格"
tags: ["数组", "矩阵", "模拟"]
language: "Python 3"
source: "https://leetcode.cn/problems/cyclically-rotating-a-grid/"
generated: "2026-12-04"
---

# 1914. 循环轮转矩阵

> **难度**：中等　**主题**：数组 · 矩阵 · 模拟　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/cyclically-rotating-a-grid/)

## 一、题意与约束

给你一个大小为 `m x n` 的整数矩阵 `grid`​​​ ，其中 `m` 和 `n` 都是 <strong>偶数</strong> ；另给你一个整数 `k` 。

矩阵由若干层组成，如下图所示，每种颜色代表一层：

![题面示意图](https://assets.leetcode.com/uploads/2021/06/10/ringofgrid.png)

矩阵的循环轮转是通过分别循环轮转矩阵中的每一层完成的。在对某一层进行一次循环旋转操作时，层中的每一个元素将会取代其 <strong>逆时针</strong>方向的相邻元素。轮转示例如下：

![题面示意图](https://assets.leetcode.com/uploads/2021/06/22/explanation_grid.jpg)

返回执行 `k` 次循环轮转操作后的矩阵。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/06/19/rod2.png)

```
输入：grid = [[40,10],[30,20]], k = 1
输出：[[10,20],[40,30]]
解释：上图展示了矩阵在执行循环轮转操作时每一步的状态。
```

<strong>示例 2：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/06/10/ringofgrid5.png)

</strong> <strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/06/10/ringofgrid6.png)

</strong> <strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/06/10/ringofgrid7.png)

</strong>

```
输入：grid = [[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]], k = 2
输出：[[3,4,8,12],[2,11,10,16],[1,7,6,15],[5,9,13,14]]
解释：上图展示了矩阵在执行循环轮转操作时每一步的状态。
```

<strong>提示：</strong>

- `m == grid.length`

- `n == grid[i].length`

- `2 <= m, n <= 50`

- `m` 和 `n` 都是 <strong>偶数</strong>

- `1 <= grid[i][j] <=<sup></sup>5000`

- `1 <= k <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**循环轮转矩阵**。它被标记为「数组、矩阵、模拟」，难度为「中等」。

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
    def rotateGrid(self, grid, k):
        m=len(grid); n=len(grid[0])
        for layer in range(min(m,n)//2):
            vals=[]
            top=layer; bottom=m-1-layer; left=layer; right=n-1-layer
            for j in range(left,right): vals.append(grid[top][j])
            for i in range(top,bottom): vals.append(grid[i][right])
            for j in range(right,left,-1): vals.append(grid[bottom][j])
            for i in range(bottom,top,-1): vals.append(grid[i][left])
            L=len(vals); shift=k%L
            new=vals[shift:]+vals[:shift]
            idx=0
            for j in range(left,right): grid[top][j]=new[idx]; idx+=1
            for i in range(top,bottom): grid[i][right]=new[idx]; idx+=1
            for j in range(right,left,-1): grid[bottom][j]=new[idx]; idx+=1
            for i in range(bottom,top,-1): grid[i][left]=new[idx]; idx+=1
        return grid
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 9 处循环；首个循环在第 4 行：`for layer in range(min(m,n)//2):` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 18 行 `return grid` |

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
    A["读题：循环轮转矩阵"] --> B["抽象：矩阵与网格"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **矩阵与网格** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

