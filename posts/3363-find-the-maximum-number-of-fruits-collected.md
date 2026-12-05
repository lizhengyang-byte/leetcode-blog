---
title: "3363. 最多可收集的水果数目"
problem_id: "3363"
slug: "find-the-maximum-number-of-fruits-collected"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "动态规划", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-the-maximum-number-of-fruits-collected/"
generated: "2026-12-05"
---

# 3363. 最多可收集的水果数目

> **难度**：困难　**主题**：数组 · 动态规划 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-the-maximum-number-of-fruits-collected/)

## 一、题意与约束

有一个游戏，游戏由 `n x n` 个房间网格状排布组成。

给你一个大小为 `n x n` 的二维整数数组 `fruits` ，其中 `fruits[i][j]` 表示房间 `(i, j)` 中的水果数目。有三个小朋友 <strong>一开始</strong> 分别从角落房间 `(0, 0)` ，`(0, n - 1)` 和 `(n - 1, 0)` 出发。

每一位小朋友都会 <strong>恰好</strong> 移动 `n - 1` 次，并到达房间 `(n - 1, n - 1)` ：

- 从 `(0, 0)` 出发的小朋友每次移动从房间 `(i, j)` 出发，可以到达 `(i + 1, j + 1)` ，`(i + 1, j)` 和 `(i, j + 1)` 房间之一（如果存在）。

- 从 `(0, n - 1)` 出发的小朋友每次移动从房间 `(i, j)` 出发，可以到达房间 `(i + 1, j - 1)` ，`(i + 1, j)` 和 `(i + 1, j + 1)` 房间之一（如果存在）。

- 从 `(n - 1, 0)` 出发的小朋友每次移动从房间 `(i, j)` 出发，可以到达房间 `(i - 1, j + 1)` ，`(i, j + 1)` 和 `(i + 1, j + 1)` 房间之一（如果存在）。

当一个小朋友到达一个房间时，会把这个房间里所有的水果都收集起来。如果有两个或者更多小朋友进入同一个房间，只有一个小朋友能收集这个房间的水果。当小朋友离开一个房间时，这个房间里不会再有水果。

请你返回三个小朋友总共 <strong>最多</strong> 可以收集多少个水果。

<strong>示例 1：</strong>

<strong>输入：</strong>fruits = [[1,2,3,4],[5,6,8,7],[9,10,11,12],[13,14,15,16]]

<strong>输出：</strong>100

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/08/07/clideo_editor_d0b446db9ba448e1a3fcdd0eecdb58d0-ezgifcom-crop.gif)

这个例子中：

- 第 1 个小朋友（绿色）的移动路径为 `(0,0) -> (1,1) -> (2,2) -> (3, 3)` 。

- 第 2 个小朋友（红色）的移动路径为 `(0,3) -> (1,2) -> (2,3) -> (3, 3)` 。

- 第 3 个小朋友（蓝色）的移动路径为 `(3,0) -> (3,1) -> (3,2) -> (3, 3)` 。

他们总共能收集 `1 + 6 + 11 + 16 + 4 + 8 + 12 + 13 + 14 + 15 = 100` 个水果。

<strong>示例 2：</strong>

<strong>输入：</strong>fruits = [[1,1],[1,1]]

<strong>输出：</strong>4

<strong>解释：</strong>

这个例子中：

- 第 1 个小朋友移动路径为 `(0,0) -> (1,1)` 。

- 第 2 个小朋友移动路径为 `(0,1) -> (1,1)` 。

- 第 3 个小朋友移动路径为 `(1,0) -> (1,1)` 。

他们总共能收集 `1 + 1 + 1 + 1 = 4` 个水果。

<strong>提示：</strong>

- `2 <= n == fruits.length == fruits[i].length <= 1000`

- `0 <= fruits[i][j] <= 1000`

## 二、思考过程

先抓住题目的对象与目标：**最多可收集的水果数目**。它被标记为「数组、动态规划、矩阵」，难度为「困难」。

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
    def maxCollectedFruits(self, fruits: List[List[int]]) -> int:
        n = len(fruits)
        NEG = -10**18
        ans = sum(fruits[i][i] for i in range(n))

        # 左上角小孩只能全走对角线；右上角小孩每行取一格且列 > 行
        prev = [NEG] * n
        prev[n - 1] = fruits[0][n - 1]
        for i in range(1, n - 1):
            cur = [NEG] * n
            for j in range(i + 1, n):
                best = prev[j - 1]
                if prev[j] > best:
                    best = prev[j]
                if j + 1 < n and prev[j + 1] > best:
                    best = prev[j + 1]
                cur[j] = best + fruits[i][j]
            prev = cur
        ans += prev[n - 1]

        # 左下角小孩每列取一格且行 > 列
        prev = [NEG] * n
        prev[n - 1] = fruits[n - 1][0]
        for j in range(1, n - 1):
            cur = [NEG] * n
            for i in range(j + 1, n):
                best = prev[i - 1]
                if prev[i] > best:
                    best = prev[i]
                if i + 1 < n and prev[i + 1] > best:
                    best = prev[i + 1]
                cur[i] = best + fruits[i][j]
            prev = cur
        ans += prev[n - 1]
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 5 行：`ans = sum(fruits[i][i] for i in range(n))` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 36 行 `return ans` |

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
    A["读题：最多可收集的水果数目"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

