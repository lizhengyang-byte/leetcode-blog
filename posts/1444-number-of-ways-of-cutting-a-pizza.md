---
title: "1444. 切披萨的方案数"
problem_id: "1444"
slug: "number-of-ways-of-cutting-a-pizza"
difficulty: "困难"
category: "动态规划"
tags: ["记忆化", "数组", "动态规划", "矩阵", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/number-of-ways-of-cutting-a-pizza/"
generated: "2026-12-05"
---

# 1444. 切披萨的方案数

> **难度**：困难　**主题**：记忆化 · 数组 · 动态规划 · 矩阵 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/number-of-ways-of-cutting-a-pizza/)

## 一、题意与约束

给你一个 `rows x cols` 大小的矩形披萨和一个整数 `k` ，矩形包含两种字符： `'A'` （表示苹果）和 `'.'` （表示空白格子）。你需要切披萨 `k-1` 次，得到 `k` 块披萨并送给别人。

切披萨的每一刀，先要选择是向垂直还是水平方向切，再在矩形的边界上选一个切的位置，将披萨一分为二。如果垂直地切披萨，那么需要把左边的部分送给一个人，如果水平地切，那么需要把上面的部分送给一个人。在切完最后一刀后，需要把剩下来的一块送给最后一个人。

请你返回确保每一块披萨包含 <strong>至少</strong> 一个苹果的切披萨方案数。由于答案可能是个很大的数字，请你返回它对 10^9 + 7 取余的结果。

<strong>示例 1：</strong>

<strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/05/10/ways_to_cut_apple_1.png)

</strong>

```
输入：pizza = ["A..","AAA","..."], k = 3
输出：3 
解释：上图展示了三种切披萨的方案。注意每一块披萨都至少包含一个苹果。
```

<strong>示例 2：</strong>

```
输入：pizza = ["A..","AA.","..."], k = 3
输出：1
```

<strong>示例 3：</strong>

```
输入：pizza = ["A..","A..","..."], k = 1
输出：1
```

<strong>提示：</strong>

- `1 <= rows, cols <= 50`

- `rows == pizza.length`

- `cols == pizza[i].length`

- `1 <= k <= 10`

- `pizza` 只包含字符 `'A'` 和 `'.'` 。

## 二、思考过程

先抓住题目的对象与目标：**切披萨的方案数**。它被标记为「记忆化、数组、动态规划、矩阵」，难度为「困难」。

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
    def ways(self, pizza, k):
        MOD = 10 ** 9 + 7
        m = len(pizza); n = len(pizza[0])
        pre = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                pre[i][j] = (pizza[i][j] == 'A') + pre[i + 1][j] + pre[i][j + 1] - pre[i + 1][j + 1]
        def has(i, j, x, y):
            return pre[i][j] - pre[x][j] - pre[i][y] + pre[x][y]
        from functools import lru_cache
        @lru_cache(maxsize=None)
        def dp(i, j, cuts):
            if cuts == 1:
                return 1 if has(i, j, m, n) else 0
            total = 0
            for r in range(i + 1, m):
                if has(i, j, r, n):
                    total = (total + dp(r, j, cuts - 1)) % MOD
            for c in range(j + 1, n):
                if has(i, j, m, c):
                    total = (total + dp(i, c, cuts - 1)) % MOD
            return total
        return dp(0, 0, k)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 5 行：`pre = [[0] * (n + 1) for _ in range(m + 1)]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 10 行 `return pre[i][j] - pre[x][j] - pre[i][y] + pre[x][y]`；第 15 行 `return 1 if has(i, j, m, n) else 0` |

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
    A["读题：切披萨的方案数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

