---
title: "1594. 矩阵的最大非负积"
problem_id: "1594"
slug: "maximum-non-negative-product-in-a-matrix"
difficulty: "中等"
category: "动态规划"
tags: ["数组", "动态规划", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-non-negative-product-in-a-matrix/"
generated: "2026-12-05"
---

# 1594. 矩阵的最大非负积

> **难度**：中等　**主题**：数组 · 动态规划 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-non-negative-product-in-a-matrix/)

## 一、题意与约束

给你一个大小为 `m x n` 的矩阵 `grid` 。最初，你位于左上角 `(0, 0)` ，每一步，你可以在矩阵中 <strong>向右</strong> 或 <strong>向下</strong> 移动。

在从左上角 `(0, 0)` 开始到右下角 `(m - 1, n - 1)` 结束的所有路径中，找出具有 <strong>最大非负积</strong> 的路径。路径的积是沿路径访问的单元格中所有整数的乘积。

返回 <strong>最大非负积</strong>对<strong>`10⁹+ 7`</strong> <strong>取余</strong> 的结果。如果最大积为 <strong>负数</strong> ，则返回<em></em>`-1` 。

<strong>注意，</strong>取余是在得到最大积之后执行的。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/12/23/product1.jpg)

```
输入：grid = [[-1,-2,-3],[-2,-3,-3],[-3,-3,-2]]
输出：-1
解释：从 (0, 0) 到 (2, 2) 的路径中无法得到非负积，所以返回 -1 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/12/23/product2.jpg)

```
输入：grid = [[1,-2,1],[1,-2,1],[3,-4,1]]
输出：8
解释：最大非负积对应的路径如图所示 (1 * 1 * -2 * -4 * 1 = 8)
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/12/23/product3.jpg)

```
输入：grid = [[1,3],[0,-4]]
输出：0
解释：最大非负积对应的路径如图所示 (1 * 0 * -4 = 0)
```

<strong>提示：</strong>

- `m == grid.length`

- `n == grid[i].length`

- `1 <= m, n <= 15`

- `-4 <= grid[i][j] <= 4`

## 二、思考过程

先抓住题目的对象与目标：**矩阵的最大非负积**。它被标记为「数组、动态规划、矩阵」，难度为「中等」。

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
    def maxProductPath(self, grid):
        MOD = 10**9 + 7
        m = len(grid)
        n = len(grid[0])
        hi = [[None] * n for _ in range(m)]
        lo = [[None] * n for _ in range(m)]
        hi[0][0] = lo[0][0] = grid[0][0]
        for i in range(m):
            for j in range(n):
                if i == 0 and j == 0:
                    continue
                v = grid[i][j]
                cands = []
                if i > 0:
                    cands.append((hi[i - 1][j], lo[i - 1][j]))
                if j > 0:
                    cands.append((hi[i][j - 1], lo[i][j - 1]))
                best_hi = None
                best_lo = None
                for h, l in cands:
                    for x in (h * v, l * v):
                        if best_hi is None or x > best_hi:
                            best_hi = x
                        if best_lo is None or x < best_lo:
                            best_lo = x
                hi[i][j] = best_hi
                lo[i][j] = best_lo
        return -1 if hi[m - 1][n - 1] < 0 else hi[m - 1][n - 1] % MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 6 行：`hi = [[None] * n for _ in range(m)]` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 29 行 `return -1 if hi[m - 1][n - 1] < 0 else hi[m - 1][n - 1] % MOD` |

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
    A["读题：矩阵的最大非负积"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

