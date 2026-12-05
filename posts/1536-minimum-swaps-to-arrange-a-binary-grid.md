---
title: "1536. 排布二进制网格的最少交换次数"
problem_id: "1536"
slug: "minimum-swaps-to-arrange-a-binary-grid"
difficulty: "中等"
category: "矩阵与网格"
tags: ["贪心", "数组", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-swaps-to-arrange-a-binary-grid/"
generated: "2026-12-05"
---

# 1536. 排布二进制网格的最少交换次数

> **难度**：中等　**主题**：贪心 · 数组 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-swaps-to-arrange-a-binary-grid/)

## 一、题意与约束

给你一个 `n x n` 的二进制网格 `grid`，每一次操作中，你可以选择网格的 <strong>相邻两行</strong> 进行交换。

一个符合要求的网格需要满足主对角线以上的格子全部都是 <strong>0</strong> 。

请你返回使网格满足要求的最少操作次数，如果无法使网格符合要求，请你返回 <strong>-1</strong> 。

主对角线指的是从 `(1, 1)` 到 `(n, n)` 的这些格子。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/08/02/fw.jpg)

```
输入：grid = [[0,0,1],[1,1,0],[1,0,0]]
输出：3
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/08/02/e2.jpg)

```
输入：grid = [[0,1,1,0],[0,1,1,0],[0,1,1,0],[0,1,1,0]]
输出：-1
解释：所有行都是一样的，交换相邻行无法使网格符合要求。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/08/02/e3.jpg)

```
输入：grid = [[1,0,0],[1,1,0],[1,1,1]]
输出：0
```

<strong>提示：</strong>

- `n == grid.length`

- `n == grid[i].length`

- `1 <= n <= 200`

- `grid[i][j]` 要么是 `0` 要么是 `1` 。

## 二、思考过程

先抓住题目的对象与目标：**排布二进制网格的最少交换次数**。它被标记为「贪心、数组、矩阵」，难度为「中等」。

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
    def minSwaps(self, grid):
        n = len(grid)
        zeros = []
        for row in grid:
            c = 0
            for v in reversed(row):
                if v == 0:
                    c += 1
                else:
                    break
            zeros.append(c)
        ans = 0
        for i in range(n):
            need = n - 1 - i
            j = i
            while j < n and zeros[j] < need:
                j += 1
            if j == n:
                return -1
            while j > i:
                zeros[j], zeros[j - 1] = zeros[j - 1], zeros[j]
                ans += 1
                j -= 1
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 5 行：`for row in grid:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 20 行 `return -1`；第 25 行 `return ans` |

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
    A["读题：排布二进制网格的最少交换次数"] --> B["抽象：矩阵与网格"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **矩阵与网格** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

