---
title: "3567. 子矩阵的最小绝对差"
problem_id: "3567"
slug: "minimum-absolute-difference-in-sliding-submatrix"
difficulty: "中等"
category: "排序与选择"
tags: ["数组", "矩阵", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-absolute-difference-in-sliding-submatrix/"
generated: "2026-12-04"
---

# 3567. 子矩阵的最小绝对差

> **难度**：中等　**主题**：数组 · 矩阵 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-absolute-difference-in-sliding-submatrix/)

## 一、题意与约束

给你一个 `m x n` 的整数矩阵 `grid` 和一个整数 `k`。

对于矩阵 `grid` 中的每个连续的 `k x k` <strong>子矩阵</strong>，计算其中任意两个 <strong>不同</strong>值 之间的 <strong>最小绝对差</strong>。

返回一个大小为 `(m - k + 1) x (n - k + 1)` 的二维数组 `ans`，其中 `ans[i][j]` 表示以 `grid` 中坐标 `(i, j)` 为左上角的子矩阵的最小绝对差。

<strong>注意</strong>：如果子矩阵中的所有元素都相同，则答案为 0。

子矩阵 `(x1, y1, x2, y2)` 是一个由选择矩阵中所有满足 `x1 <= x <= x2` 且 `y1 <= y <= y2` 的单元格 `matrix[x][y]` 组成的矩阵。

<strong>示例 1：</strong>

<strong>输入：</strong> grid = [[1,8],[3,-2]], k = 2

<strong>输出：</strong> [[2]]

<strong>解释：</strong>

- 只有一个可能的 `k x k` 子矩阵：`[[1, 8], [3, -2]]`。

- 子矩阵中的不同值为 `[1, 8, 3, -2]`。

- 子矩阵中的最小绝对差为 `|1 - 3| = 2`。因此，答案为 `[[2]]`。

<strong>示例 2：</strong>

<strong>输入：</strong> grid = [[3,-1]], k = 1

<strong>输出：</strong> [[0,0]]

<strong>解释：</strong>

- 每个 `k x k` 子矩阵中只有一个不同的元素。

- 因此，答案为 `[[0, 0]]`。

<strong>示例 3：</strong>

<strong>输入：</strong> grid = [[1,-2,3],[2,3,5]], k = 2

<strong>输出：</strong> [[1,2]]

<strong>解释：</strong>

- 有两个可能的 `k × k` 子矩阵：

- 以 `(0, 0)` 为起点的子矩阵：`[[1, -2], [2, 3]]`。

- 子矩阵中的不同值为 `[1, -2, 2, 3]`。

- 子矩阵中的最小绝对差为 `|1 - 2| = 1`。

- 以 `(0, 1)` 为起点的子矩阵：`[[-2, 3], [3, 5]]`。

- 子矩阵中的不同值为 `[-2, 3, 5]`。

- 子矩阵中的最小绝对差为 `|3 - 5| = 2`。

- 因此，答案为 `[[1, 2]]`。

<strong>提示：</strong>

- `1 <= m == grid.length <= 30`

- `1 <= n == grid[i].length <= 30`

- `-10⁵<= grid[i][j] <= 10⁵`

- `1 <= k <= min(m, n)`

## 二、思考过程

先抓住题目的对象与目标：**子矩阵的最小绝对差**。它被标记为「数组、矩阵、排序」，难度为「中等」。

第一层思考：排序把无序集合变成可利用的单调结构；很多“第 k 小/相邻差/区间合并”问题在排序后只需一次线性扫描。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **排序与选择**。形式化建模如下：

排序建立全序关系 $\preceq$，使任意相邻元素满足 $a_i\preceq a_{i+1}$。比较排序的决策树下界为
$$T(n)\ge \log_2(n!)=\Theta(n\log n).$$
排序后，第 $k$ 小、相邻差与区间合并都可在线性扫描中解决。

![排序与选择结构示意图](../assets/diagrams/sort.svg)

*图：排序把无序集合变成单调序列。*

## 四、算法设计

1. 确定排序键
2. 排序或维护前 k
3. 线性扫描统计
4. 输出结果

## 五、代码实现

```python3
class Solution:
    def minAbsDiff(self, grid: List[List[int]], k: int) -> List[List[int]]:
        m = len(grid)
        n = len(grid[0])
        res = [[0] * (n - k + 1) for _ in range(m - k + 1)]
        for i in range(m - k + 1):
            for j in range(n - k + 1):
                vals = sorted({grid[r][c] for r in range(i, i + k) for c in range(j, j + k)})
                best = 10 ** 18
                for t in range(1, len(vals)):
                    d = vals[t] - vals[t - 1]
                    if d < best:
                        best = d
                res[i][j] = 0 if best == 10 ** 18 else best
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 5 行：`res = [[0] * (n - k + 1) for _ in range(m - k + 1)]` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 15 行 `return res` |

代码的骨架是“维护 排序与选择 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

比较排序的每次交换消除一个逆序；排序后全序成立。基于比较的决策树下界由 $n!$ 种可能排列推出。

## 八、复杂度分析

- **时间**：O(n log n)（比较排序）或 O(n + k)（计数排序）
- **空间**：O(n) 或 O(1)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 比较器是否满足全序
- 相同键的稳定性
- 第 k 小从 0 还是 1 开始

## 十、算法地图

```mermaid
flowchart LR
    A["读题：子矩阵的最小绝对差"] --> B["抽象：排序与选择"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **排序与选择** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

