---
title: "1275. 找出井字棋的获胜者"
problem_id: "1275"
slug: "find-winner-on-a-tic-tac-toe-game"
difficulty: "简单"
category: "哈希表"
tags: ["数组", "哈希表", "矩阵", "模拟"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-winner-on-a-tic-tac-toe-game/"
generated: "2026-12-05"
---

# 1275. 找出井字棋的获胜者

> **难度**：简单　**主题**：数组 · 哈希表 · 矩阵 · 模拟　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-winner-on-a-tic-tac-toe-game/)

## 一、题意与约束

<strong>井字棋</strong>是由两个玩家<em></em>`A` 和 `B` 在 `3 x 3` 的棋盘上进行的游戏。井字棋游戏的规则如下：

- 玩家轮流将棋子放在空方格 (`' '`) 上。

- 第一个玩家 `A` 总是用 `'X'` 作为棋子，而第二个玩家 `B` 总是用 `'O'` 作为棋子。

- `'X'` 和 `'O'` 只能放在空方格中，而不能放在已经被占用的方格上。

- 只要有 <strong>3</strong> 个相同的（非空）棋子排成一条直线（行、列、对角线）时，游戏结束。

- 如果所有方块都放满棋子（不为空），游戏也会结束。

- 游戏结束后，棋子无法再进行任何移动。

给你一个数组 `moves`，其中 `moves[i] = [row<sub>i</sub>, col<sub>i</sub>]` 表示第 `i` 次移动在 `grid[row<sub>i</sub>][col<sub>i</sub>]`。如果游戏存在获胜者（`A` 或 `B`），就返回该游戏的获胜者；如果游戏以平局结束，则返回 `"Draw"`；如果仍会有行动（游戏未结束），则返回 `"Pending"`。

你可以假设 `moves` 都 <strong>有效</strong>（遵循 <strong>井字棋</strong> 规则），网格最初是空的，`A` 将先行动。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/09/22/xo1-grid.jpg)

```
输入：moves = [[0,0],[2,0],[1,1],[2,1],[2,2]]
输出："A"
解释："A" 获胜，他总是先走。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/09/22/xo2-grid.jpg)

```
输入：moves = [[0,0],[1,1],[0,1],[0,2],[1,0],[2,0]]
输出："B"
解释："B" 获胜。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/09/22/xo3-grid.jpg)

```
输入：moves = [[0,0],[1,1],[2,0],[1,0],[1,2],[2,1],[0,1],[0,2],[2,2]]
输出："Draw"
解释：由于没有办法再行动，游戏以平局结束。
```

<strong>提示：</strong>

- `1 <= moves.length <= 9`

- `moves[i].length == 2`

- `0 <= moves[i][j] <= 2`

- `moves` 里没有重复的元素。

- `moves` 遵循井字棋的规则。

## 二、思考过程

先抓住题目的对象与目标：**找出井字棋的获胜者**。它被标记为「数组、哈希表、矩阵、模拟」，难度为「简单」。

第一层思考：需要频繁回答“这个值出现过吗/出现几次/上次在哪里”。哈希表把查询从线性比较降为期望常数时间，用空间换时间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **哈希表**。形式化建模如下：

把值域 $U$ 映射到桶数组 $B[0..m-1]$：
$$h:U\to\lbrace 0,\ldots,m-1\rbrace.$$
理想均匀假设下，单次查找的期望代价为 $O(1+\alpha)$，其中 $\alpha=n/m$ 为装载因子。若用链地址法，桶内比较次数服从参数很小的分布。

![哈希表结构示意图](../assets/diagrams/hash.svg)

*图：桶与链地址法：键经哈希进入桶，冲突串成链。*

## 四、算法设计

1. 选择键与值
2. 边扫描边插入/查询
3. 命中时更新答案
4. 处理重复键

## 五、代码实现

```python3
class Solution:
    def tictactoe(self, moves: list) -> str:
        board = [[' ']*3 for _ in range(3)]
        for i, (r, c) in enumerate(moves):
            board[r][c] = 'A' if i % 2 == 0 else 'B'
        lines = [[board[i][j] for j in range(3)] for i in range(3)]
        lines += [[board[i][j] for i in range(3)] for j in range(3)]
        lines += [[board[i][i] for i in range(3)], [board[i][2-i] for i in range(3)]]
        for line in lines:
            if line[0] != ' ' and line[0] == line[1] == line[2]:
                return line[0]
        return 'Draw' if len(moves) == 9 else 'Pending'
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 3 行：`board = [[' ']*3 for _ in range(3)]` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 11 行 `return line[0]`；第 12 行 `return 'Draw' if len(moves) == 9 else 'Pending'` |

代码的骨架是“维护 哈希表 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

每个键经同一哈希函数落入唯一桶；插入与查询访问同一桶，故能找回全部同键记录。

## 八、复杂度分析

- **时间**：期望 O(n)，最坏 O(n²)（哈希退化时）
- **空间**：O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 键是否存在与键值为 0 的区分
- 重复元素计数
- 哈希冲突与最坏复杂度

## 十、算法地图

```mermaid
flowchart LR
    A["读题：找出井字棋的获胜者"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

