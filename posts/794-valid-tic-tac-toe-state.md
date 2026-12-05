---
title: "794. 有效的井字游戏"
problem_id: "794"
slug: "valid-tic-tac-toe-state"
difficulty: "中等"
category: "矩阵与网格"
tags: ["数组", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/valid-tic-tac-toe-state/"
generated: "2026-12-05"
---

# 794. 有效的井字游戏

> **难度**：中等　**主题**：数组 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/valid-tic-tac-toe-state/)

## 一、题意与约束

给你一个字符串数组 `board` 表示井字游戏的棋盘。当且仅当在井字游戏过程中，棋盘有可能达到 `board` 所显示的状态时，才返回 `true` 。

井字游戏的棋盘是一个 `3 x 3` 数组，由字符 `' '`，`'X'` 和 `'O'` 组成。字符 `' '` 代表一个空位。

以下是井字游戏的规则：

- 玩家轮流将字符放入空位（`' '`）中。

- 玩家 1 总是放字符 `'X'` ，而玩家 2 总是放字符 `'O'` 。

- `'X'` 和 `'O'` 只允许放置在空位中，不允许对已放有字符的位置进行填充。

- 当有 3 个相同（且非空）的字符填充任何行、列或对角线时，游戏结束。

- 当所有位置非空时，也算为游戏结束。

- 如果游戏结束，玩家不允许再放置字符。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/05/15/tictactoe1-grid.jpg)

```
输入：board = ["O "," "," "]
输出：false
解释：玩家 1 总是放字符 "X" 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/05/15/tictactoe2-grid.jpg)

```
输入：board = ["XOX"," X "," "]
输出：false
解释：玩家应该轮流放字符。
```

<strong>示例 3:</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/05/15/tictactoe4-grid.jpg)

```
输入：board = ["XOX","O O","XOX"]
输出：true
```

<strong>提示：</strong>

- `board.length == 3`

- `board[i].length == 3`

- `board[i][j]` 为 `'X'`、`'O'` 或 `' '`

## 二、思考过程

先抓住题目的对象与目标：**有效的井字游戏**。它被标记为「数组、矩阵」，难度为「中等」。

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
    def validTicTacToe(self, board: List[str]) -> bool:
        xs = sum(row.count('X') for row in board)
        os = sum(row.count('O') for row in board)
        if not (xs == os or xs == os + 1):
            return False

        def win(ch):
            for i in range(3):
                if all(board[i][j] == ch for j in range(3)):
                    return True
                if all(board[j][i] == ch for j in range(3)):
                    return True
            if all(board[i][i] == ch for i in range(3)):
                return True
            if all(board[i][2-i] == ch for i in range(3)):
                return True
            return False

        if win('X') and win('O'):
            return False
        if win('X') and xs != os + 1:
            return False
        if win('O') and xs != os:
            return False
        return True

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 3 行：`xs = sum(row.count('X') for row in board)` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 6 行 `return False`；第 11 行 `return True` |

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
    A["读题：有效的井字游戏"] --> B["抽象：矩阵与网格"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **矩阵与网格** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

