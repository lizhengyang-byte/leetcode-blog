---
title: "529. 扫雷游戏"
problem_id: "529"
slug: "minesweeper"
difficulty: "中等"
category: "回溯与搜索"
tags: ["深度优先搜索", "广度优先搜索", "数组", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/minesweeper/"
generated: "2026-12-05"
---

# 529. 扫雷游戏

> **难度**：中等　**主题**：深度优先搜索 · 广度优先搜索 · 数组 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minesweeper/)

## 一、题意与约束

让我们一起来玩扫雷游戏！

给你一个大小为 `m x n` 二维字符矩阵 `board` ，表示扫雷游戏的盘面，其中：

- `'M'` 代表一个 <strong>未挖出的</strong> 地雷，

- `'E'` 代表一个<strong>未挖出的</strong>空方块，

- `'B'`<strong></strong>代表没有相邻（上，下，左，右，和所有4个对角线）地雷的<strong>已挖出的</strong>空白方块，

- <strong>数字</strong>（`'1'` 到 `'8'`）表示有多少地雷与这块<strong>已挖出的</strong> 方块相邻，

- `'X'` 则表示一个<strong>已挖出的</strong> 地雷。

给你一个整数数组 `click` ，其中 `click = [click<sub>r</sub>, click<sub>c</sub>]` 表示在所有<strong>未挖出的</strong>方块（`'M'` 或者 `'E'`）中的下一个点击位置（`click<sub>r</sub>` 是行下标，`click<sub>c</sub>` 是列下标）。

根据以下规则，返回相应位置被点击后对应的盘面：

- 如果一个地雷（`'M'`）被挖出，游戏就结束了- 把它改为 `'X'` 。

- 如果一个<strong>没有相邻地雷</strong>的空方块（`'E'`）被挖出，修改它为（`'B'`），并且所有和其相邻的<strong>未挖出</strong>方块都应该被递归地揭露。

- 如果一个<strong>至少与一个地雷相邻</strong> 的空方块（`'E'`）被挖出，修改它为数字（`'1'` 到 `'8'` ），表示相邻地雷的数量。

- 如果在此次点击中，若无更多方块可被揭露，则返回盘面。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/08/09/untitled.jpeg)

```
输入：board = [["E","E","E","E","E"],["E","E","M","E","E"],["E","E","E","E","E"],["E","E","E","E","E"]], click = [3,0]
输出：[["B","1","E","1","B"],["B","1","M","1","B"],["B","1","1","1","B"],["B","B","B","B","B"]]
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/08/09/untitled-2.jpeg)

```
输入：board = [["B","1","E","1","B"],["B","1","M","1","B"],["B","1","1","1","B"],["B","B","B","B","B"]], click = [1,2]
输出：[["B","1","E","1","B"],["B","1","X","1","B"],["B","1","1","1","B"],["B","B","B","B","B"]]
```

<strong>提示：</strong>

- `m == board.length`

- `n == board[i].length`

- `1 <= m, n <= 50`

- `board[i][j]` 为 `'M'`、`'E'`、`'B'` 或数字 `'1'` 到 `'8'` 中的一个

- `click.length == 2`

- `0 <= click<sub>r</sub>< m`

- `0 <= click<sub>c</sub>< n`

- `board[click<sub>r</sub>][click<sub>c</sub>]` 为 `'M'` 或 `'E'`

## 二、思考过程

先抓住题目的对象与目标：**扫雷游戏**。它被标记为「深度优先搜索、广度优先搜索、数组、矩阵」，难度为「中等」。

第一层思考：把解空间看成一棵决策树：每层做一个选择，进入下一层，失败则撤销选择。剪枝的本质是提前证明某个分支不可能产生更优解。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **回溯与搜索**。形式化建模如下：

解空间是一棵决策树，根为空选择，深度为决策步数。搜索复杂度为
$$O\left(\sum_{d=0}^{D} b_d\right),$$
其中 $b_d$ 是第 $d$ 层有效分支数。剪枝通过证明“该子树不可能优于当前界”来减少 $b_d$。

![回溯与搜索结构示意图](../assets/diagrams/backtrack.svg)

*图：决策树：进入分支、失败撤销、剪枝提前否定。*

## 四、算法设计

1. 确定每层决策
2. 尝试候选并递归
3. 失败撤销
4. 达到目标更新答案/剪枝

## 五、代码实现

```python3
from typing import List

class Solution:
    def updateBoard(self, board: List[List[str]], click: List[int]) -> List[List[str]]:
        m, n = len(board), len(board[0])
        r, c = click
        if board[r][c] == 'M':
            board[r][c] = 'X'
            return board

        def count_mines(i, j):
            cnt = 0
            for di in (-1, 0, 1):
                for dj in (-1, 0, 1):
                    if di == 0 and dj == 0:
                        continue
                    x, y = i + di, j + dj
                    if 0 <= x < m and 0 <= y < n and board[x][y] == 'M':
                        cnt += 1
            return cnt

        def dfs(i, j):
            if not (0 <= i < m and 0 <= j < n) or board[i][j] != 'E':
                return
            cnt = count_mines(i, j)
            if cnt:
                board[i][j] = str(cnt)
                return
            board[i][j] = 'B'
            for di in (-1, 0, 1):
                for dj in (-1, 0, 1):
                    if di or dj:
                        dfs(i + di, j + dj)

        dfs(r, c)
        return board

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 13 行：`for di in (-1, 0, 1):` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 搜索函数展开状态空间 |
| 返回 | 第 9 行 `return board`；第 20 行 `return cnt` |

代码的骨架是“维护 回溯与搜索 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

搜索树覆盖全部决策组合；撤销操作恢复现场，保证不同分支互不污染；剪枝只删除可证明不优的分支。

## 八、复杂度分析

- **时间**：O(搜索树节点数)，最坏指数级；需靠剪枝控制
- **空间**：O(递归深度) 及状态存储

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 撤销是否完整
- 重复分支剪枝
- 递归终止条件

## 十、算法地图

```mermaid
flowchart LR
    A["读题：扫雷游戏"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

