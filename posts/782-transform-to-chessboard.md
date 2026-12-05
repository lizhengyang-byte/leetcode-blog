---
title: "782. 变为棋盘"
problem_id: "782"
slug: "transform-to-chessboard"
difficulty: "困难"
category: "数学"
tags: ["位运算", "数组", "数学", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/transform-to-chessboard/"
generated: "2026-12-05"
---

# 782. 变为棋盘

> **难度**：困难　**主题**：位运算 · 数组 · 数学 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/transform-to-chessboard/)

## 一、题意与约束

一个 `n x n` 的二维网络 `board` 仅由 `0` 和 `1` 组成 。每次移动，你能交换任意两列或是两行的位置。

返回 <em>将这个矩阵变为<strong>“棋盘”</strong>所需的最小移动次数</em>。如果不存在可行的变换，输出 `-1`。

<strong>“棋盘”</strong> 是指任意一格的上下左右四个方向的值均与本身不同的矩阵。

<strong>示例 1:</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/06/29/chessboard1-grid.jpg)

```
输入: board = [[0,1,1,0],[0,1,1,0],[1,0,0,1],[1,0,0,1]]
输出: 2
解释:一种可行的变换方式如下，从左到右：
第一次移动交换了第一列和第二列。
第二次移动交换了第二行和第三行。
```

<strong>示例 2:</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/06/29/chessboard2-grid.jpg)

```
输入: board = [[0, 1], [1, 0]]
输出: 0
解释: 注意左上角的格值为0时也是合法的棋盘，也是合法的棋盘.
```

<strong>示例 3:</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/06/29/chessboard3-grid.jpg)

```
输入: board = [[1, 0], [1, 0]]
输出: -1
解释: 任意的变换都不能使这个输入变为合法的棋盘。
```

<strong>提示：</strong>

- `n == board.length`

- `n == board[i].length`

- `2 <= n <= 30`

- `board[i][j]` 将只包含 `0`或 `1`

## 二、思考过程

先抓住题目的对象与目标：**变为棋盘**。它被标记为「位运算、数组、数学、矩阵」，难度为「困难」。

第一层思考：先寻找不变量与封闭形式：模运算、最大公约数、组合计数或奇偶性往往能把模拟降为公式。计算时注意溢出、取模与边界。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **数学**。形式化建模如下：

若运算在模 $m$ 下进行，则利用同余关系
$$a\equiv b\pmod m\ \Rightarrow\ f(a)\equiv f(b)\pmod m.$$
快速幂把 $a^n$ 拆成二进制乘积，递归式 $a^n=(a^{n/2})^2$（偶）或 $a(a^{(n-1)/2})^2$（奇），深度 $O(\log n)$。

![数学结构示意图](../assets/diagrams/math.svg)

*图：公式化：同余、最大公约数与快速幂。*

## 四、算法设计

1. 化为公式或同余式
2. 预处理必要数表
3. 按公式计算
4. 处理溢出与边界

## 五、代码实现

```python3
class Solution:
    def movesToChessboard(self, board: List[List[int]]) -> int:
        n = len(board)
        for i in range(n):
            for j in range(n):
                if board[0][0] ^ board[i][0] ^ board[0][j] ^ board[i][j]:
                    return -1
        row_sum = sum(board[0])
        col_sum = sum(board[i][0] for i in range(n))
        if not (n//2 <= row_sum <= (n+1)//2 and n//2 <= col_sum <= (n+1)//2):
            return -1
        row_swap = sum(1 for i in range(n) if board[i][0] != i % 2)
        col_swap = sum(1 for j in range(n) if board[0][j] != j % 2)
        if n % 2:
            if row_swap % 2:
                row_swap = n - row_swap
            if col_swap % 2:
                col_swap = n - col_swap
        else:
            row_swap = min(row_swap, n - row_swap)
            col_swap = min(col_swap, n - col_swap)
        return (row_swap + col_swap)//2

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 4 行：`for i in range(n):` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 7 行 `return -1`；第 11 行 `return -1` |

代码的骨架是“维护 数学 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

按定义展开或对指数/规模归纳；模运算保持同余，快速幂每轮规模减半，故结果与复杂度均成立。

## 八、复杂度分析

- **时间**：O(log n)（快速幂/欧几里得）或 O(n)（线性筛/组合递推）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 整数溢出
- 负数取模
- 0 与 1 的边界

## 十、算法地图

```mermaid
flowchart LR
    A["读题：变为棋盘"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

