---
title: "764. 最大加号标志"
problem_id: "764"
slug: "largest-plus-sign"
difficulty: "中等"
category: "动态规划"
tags: ["数组", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/largest-plus-sign/"
generated: "2026-12-05"
---

# 764. 最大加号标志

> **难度**：中等　**主题**：数组 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/largest-plus-sign/)

## 一、题意与约束

在一个 `n x n` 的矩阵 `grid` 中，除了在数组 `mines` 中给出的元素为 `0`，其他每个元素都为 `1`。`mines[i] = [x<sub>i</sub>, y<sub>i</sub>]`表示 `grid[x<sub>i</sub>][y<sub>i</sub>] == 0`

返回 <em></em>`grid`<em>中包含`1`的最大的<strong>轴对齐</strong>加号标志的阶数</em> 。如果未找到加号标志，则返回 `0` 。

一个 `k` 阶由 <em>`1`</em> 组成的 <strong>“轴对称”加号标志</strong> 具有中心网格 `grid[r][c] == 1` ，以及4个从中心向上、向下、向左、向右延伸，长度为 `k-1`，由 `1` 组成的臂。注意，只有加号标志的所有网格要求为 `1` ，别的网格可能为 `0` 也可能为 `1` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/06/13/plus1-grid.jpg)

```
输入: n = 5, mines = [[4, 2]]
输出: 2
解释: 在上面的网格中，最大加号标志的阶只能是2。一个标志已在图中标出。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/06/13/plus2-grid.jpg)

```
输入: n = 1, mines = [[0, 0]]
输出: 0
解释: 没有加号标志，返回 0 。
```

<strong>提示：</strong>

- `1 <= n <= 500`

- `1 <= mines.length <= 5000`

- `0 <= x<sub>i</sub>, y<sub>i</sub>< n`

- 每一对 `(x<sub>i</sub>, y<sub>i</sub>)` 都 <strong>不重复</strong>​​​​​​​

## 二、思考过程

先抓住题目的对象与目标：**最大加号标志**。它被标记为「数组、动态规划」，难度为「中等」。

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
    def orderOfLargestPlusSign(self, n: int, mines: list[list[int]]) -> int:
        grid = [[1] * n for _ in range(n)]
        for x, y in mines:
            grid[x][y] = 0
        L = [[0] * n for _ in range(n)]
        R = [[0] * n for _ in range(n)]
        U = [[0] * n for _ in range(n)]
        D = [[0] * n for _ in range(n)]
        for r in range(n):
            run = 0
            for c in range(n):
                run = run + 1 if grid[r][c] else 0
                L[r][c] = run
            run = 0
            for c in range(n - 1, -1, -1):
                run = run + 1 if grid[r][c] else 0
                R[r][c] = run
        for c in range(n):
            run = 0
            for r in range(n):
                run = run + 1 if grid[r][c] else 0
                U[r][c] = run
            run = 0
            for r in range(n - 1, -1, -1):
                run = run + 1 if grid[r][c] else 0
                D[r][c] = run
        ans = 0
        for r in range(n):
            for c in range(n):
                if grid[r][c]:
                    ans = max(ans, min(L[r][c], R[r][c], U[r][c], D[r][c]))
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 14 处循环；首个循环在第 3 行：`grid = [[1] * n for _ in range(n)]` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 33 行 `return ans` |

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
    A["读题：最大加号标志"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

