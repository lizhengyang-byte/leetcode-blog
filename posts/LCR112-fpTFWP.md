---
title: "LCR 112. 矩阵中的最长递增路径"
problem_id: "LCR 112"
slug: "fpTFWP"
difficulty: "困难"
category: "动态规划"
tags: ["深度优先搜索", "广度优先搜索", "图", "拓扑排序", "记忆化", "数组", "动态规划", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/fpTFWP/"
generated: "2026-12-05"
---

# LCR 112. 矩阵中的最长递增路径

> **难度**：困难　**主题**：深度优先搜索 · 广度优先搜索 · 图 · 拓扑排序 · 记忆化 · 数组 · 动态规划 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/fpTFWP/)

## 一、题意与约束

给定一个 `m x n` 整数矩阵 `matrix` ，找出其中 <strong>最长递增路径</strong> 的长度。

对于每个单元格，你可以往上，下，左，右四个方向移动。 <strong>不能</strong> 在 <strong>对角线</strong> 方向上移动或移动到 <strong>边界外</strong>（即不允许环绕）。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/01/05/grid1.jpg)

```
输入：matrix = [[9,9,4],[6,6,8],[2,1,1]]
输出：4 
解释：最长递增路径为 [1, 2, 6, 9]。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/01/27/tmp-grid.jpg)

```
输入：matrix = [[3,4,5],[3,2,6],[2,2,1]]
输出：4 
解释：最长递增路径是 [3, 4, 5, 6]。注意不允许在对角线方向上移动。
```

<strong>示例 3：</strong>

```
输入：matrix = [[1]]
输出：1
```

<strong>提示：</strong>

- `m == matrix.length`

- `n == matrix[i].length`

- `1 <= m, n <= 200`

- `0 <= matrix[i][j] <= 2³¹- 1`

注意：本题与主站 329 题相同： [https://leetcode.cn/problems/longest-increasing-path-in-a-matrix/](https://leetcode.cn/problems/longest-increasing-path-in-a-matrix/)

## 二、思考过程

先抓住题目的对象与目标：**矩阵中的最长递增路径**。它被标记为「深度优先搜索、广度优先搜索、图、拓扑排序」，难度为「困难」。

第一层思考：把“求一个最优值/方案数”转成“求一组状态的值”。先确定最后一步从哪里来，再倒推状态转移；用表格保存重叠子问题的答案，避免重复搜索。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **动态规划**。形式化建模如下：

设状态集合为 $S$，$dp[s]$ 表示到达状态 $s$ 的最优值或方案数。转移写作
$$dp[s]=\operatorname*{opt}_{t\in \operatorname{pre}(s)}\lbrace dp[t]\oplus w(t,s)\rbrace,$$
其中 $\operatorname{pre}(s)$ 是前驱集合，$\oplus$ 依题意取加、取最小或计数相加。初始状态满足 $dp[s_0]=base$，最终答案是目标状态的值。

![动态规划结构示意图](../assets/diagrams/dp.svg)

*图：状态依赖图：先算前驱，再算当前状态。*

## 四、算法设计

1. 定义状态与答案的对应关系
2. 写出转移方程和初值
3. 按依赖顺序递推
4. 从目标状态取答案

## 五、代码实现

```python3
class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        if not matrix or not matrix[0]:
            return 0
        n = len(matrix); m = len(matrix[0])
        cells = sorted((matrix[i][j], i, j) for i in range(n) for j in range(m))
        dp = [[0] * m for _ in range(n)]
        ans = 0
        for v, i, j in cells:
            best = 0
            if i > 0 and matrix[i-1][j] < v: best = max(best, dp[i-1][j])
            if i + 1 < n and matrix[i+1][j] < v: best = max(best, dp[i+1][j])
            if j > 0 and matrix[i][j-1] < v: best = max(best, dp[i][j-1])
            if j + 1 < m and matrix[i][j+1] < v: best = max(best, dp[i][j+1])
            dp[i][j] = best + 1
            if dp[i][j] > ans: ans = dp[i][j]
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 6 行：`cells = sorted((matrix[i][j], i, j) for i in range(n) for j in range(m))` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 4 行 `return 0`；第 17 行 `return ans` |

代码的骨架是“维护 动态规划 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

归纳假设：所有前驱状态的最优值已正确。转移枚举了到达当前状态的最后一步，故不漏解；取最优或计数相加保持最优性/计数完备性。

## 八、复杂度分析

- **时间**：O(状态数 × 单状态转移数)，常见为 O(n)、O(n²) 或 O(n·W)
- **空间**：O(状态数)，可用滚动数组压缩

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 初始化是否覆盖空状态/长度为 1 的状态
- 转移顺序是否保证前驱先算
- 答案取最大值还是计数相加

## 十、算法地图

```mermaid
flowchart LR
    A["读题：矩阵中的最长递增路径"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

