---
title: "2267. 检查是否有合法括号字符串路径"
problem_id: "2267"
slug: "check-if-there-is-a-valid-parentheses-string-path"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "动态规划", "矩阵", "括号序列"]
language: "Python 3"
source: "https://leetcode.cn/problems/check-if-there-is-a-valid-parentheses-string-path/"
generated: "2026-12-05"
---

# 2267. 检查是否有合法括号字符串路径

> **难度**：困难　**主题**：数组 · 动态规划 · 矩阵 · 括号序列　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/check-if-there-is-a-valid-parentheses-string-path/)

## 一、题意与约束

一个括号字符串是一个 <strong>非空</strong> 且只包含 `'('` 和 `')'` 的字符串。如果下面 <strong>任意</strong> 条件为 <strong>真</strong> ，那么这个括号字符串就是 <strong>合法的</strong> 。

- 字符串是 `()` 。

- 字符串可以表示为 `AB`（`A` 连接 `B`），`A` 和 `B` 都是合法括号序列。

- 字符串可以表示为 `(A)` ，其中 `A` 是合法括号序列。

给你一个 `m x n` 的括号网格图矩阵 `grid` 。网格图中一个 <strong>合法括号路径</strong> 是满足以下所有条件的一条路径：

- 路径开始于左上角格子 `(0, 0)` 。

- 路径结束于右下角格子 `(m - 1, n - 1)` 。

- 路径每次只会向 <strong>下</strong> 或者向 <strong>右</strong> 移动。

- 路径经过的格子组成的括号字符串是<strong>合法</strong> 的。

如果网格图中存在一条 <strong>合法括号路径</strong> ，请返回 `true` ，否则返回 `false` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/03/15/example1drawio.png)

```
输入：grid = [["(","(","("],[")","(",")"],["(","(",")"],["(","(",")"]]
输出：true
解释：上图展示了两条路径，它们都是合法括号字符串路径。
第一条路径得到的合法字符串是 "()(())" 。
第二条路径得到的合法字符串是 "((()))" 。
注意可能有其他的合法括号字符串路径。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/03/15/example2drawio.png)

```
输入：grid = [[")",")"],["(","("]]
输出：false
解释：两条可行路径分别得到 "))(" 和 ")((" 。由于它们都不是合法括号字符串，我们返回 false 。
```

<strong>提示：</strong>

- `m == grid.length`

- `n == grid[i].length`

- `1 <= m, n <= 100`

- `grid[i][j]` 要么是 `'('` ，要么是 `')'` 。

## 二、思考过程

先抓住题目的对象与目标：**检查是否有合法括号字符串路径**。它被标记为「数组、动态规划、矩阵、括号序列」，难度为「困难」。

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
    def hasValidPath(self, grid: List[List[str]]) -> bool:
        m = len(grid)
        n = len(grid[0])
        if (m + n - 1) % 2 != 0:
            return False
        if grid[0][0] != '(' or grid[m - 1][n - 1] != ')':
            return False
        lim = m + n
        mask = (1 << (lim + 2)) - 1
        dp = [[0] * n for _ in range(m)]
        dp[0][0] = 1
        for i in range(m):
            for j in range(n):
                cur = dp[i][j]
                if cur == 0:
                    continue
                if grid[i][j] == '(':
                    cur <<= 1
                else:
                    cur >>= 1
                if i == m - 1 and j == n - 1:
                    dp[i][j] = cur
                    continue
                cur &= mask
                if i + 1 < m:
                    dp[i + 1][j] |= cur
                if j + 1 < n:
                    dp[i][j + 1] |= cur
        return bool(dp[m - 1][n - 1] & 1)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 12 行：`dp = [[0] * n for _ in range(m)]` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 7 行 `return False`；第 9 行 `return False` |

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
    A["读题：检查是否有合法括号字符串路径"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

