---
title: "1301. 最大得分的路径数目"
problem_id: "1301"
slug: "number-of-paths-with-max-score"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "动态规划", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/number-of-paths-with-max-score/"
generated: "2026-12-05"
---

# 1301. 最大得分的路径数目

> **难度**：困难　**主题**：数组 · 动态规划 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/number-of-paths-with-max-score/)

## 一、题意与约束

给你一个正方形字符数组 `board` ，你从数组最右下方的字符 `'S'` 出发。

你的目标是到达数组最左上角的字符 `'E'` ，数组剩余的部分为数字字符 `1, 2, ..., 9` 或者障碍 `'X'`。在每一步移动中，你可以向上、向左或者左上方移动，可以移动的前提是到达的格子没有障碍。

一条路径的 「得分」 定义为：路径上所有数字的和。

请你返回一个列表，包含两个整数：第一个整数是 「得分」 的最大值，第二个整数是得到最大得分的方案数，请把结果对 <strong>`10^9 + 7`</strong> <strong>取余</strong>。

如果没有任何路径可以到达终点，请返回 `[0, 0]` 。

<strong>示例 1：</strong>

```
输入：board = ["E23","2X2","12S"]
输出：[7,1]
```

<strong>示例 2：</strong>

```
输入：board = ["E12","1X1","21S"]
输出：[4,2]
```

<strong>示例 3：</strong>

```
输入：board = ["E11","XXX","11S"]
输出：[0,0]
```

<strong>提示：</strong>

- `2 <= board.length == board[i].length <= 100`

## 二、思考过程

先抓住题目的对象与目标：**最大得分的路径数目**。它被标记为「数组、动态规划、矩阵」，难度为「困难」。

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
    def pathsWithMaxScore(self, board):
        MOD = 10 ** 9 + 7
        n = len(board)
        NEG = float('-inf')
        score = [[NEG] * n for _ in range(n)]
        ways = [[0] * n for _ in range(n)]
        score[n - 1][n - 1] = 0
        ways[n - 1][n - 1] = 1
        for i in range(n - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                if board[i][j] in 'SX':
                    if i == n - 1 and j == n - 1:
                        pass
                    continue
                best = NEG
                cnt = 0
                for ni, nj in ((i + 1, j), (i, j + 1), (i + 1, j + 1)):
                    if ni < n and nj < n and score[ni][nj] != NEG:
                        if score[ni][nj] > best:
                            best = score[ni][nj]
                            cnt = ways[ni][nj]
                        elif score[ni][nj] == best:
                            cnt = (cnt + ways[ni][nj]) % MOD
                if best != NEG:
                    val = 0 if board[i][j] == 'E' else int(board[i][j])
                    score[i][j] = best + val
                    ways[i][j] = cnt
        if score[0][0] == NEG:
            return [0, 0]
        return [score[0][0] % MOD, ways[0][0] % MOD]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 6 行：`score = [[NEG] * n for _ in range(n)]` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 30 行 `return [0, 0]`；第 31 行 `return [score[0][0] % MOD, ways[0][0] % MOD]` |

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
    A["读题：最大得分的路径数目"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

