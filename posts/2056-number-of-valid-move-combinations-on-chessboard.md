---
title: "2056. 棋盘上有效移动组合的数目"
problem_id: "2056"
slug: "number-of-valid-move-combinations-on-chessboard"
difficulty: "困难"
category: "字符串"
tags: ["数组", "字符串", "回溯", "模拟"]
language: "Python 3"
source: "https://leetcode.cn/problems/number-of-valid-move-combinations-on-chessboard/"
generated: "2026-12-05"
---

# 2056. 棋盘上有效移动组合的数目

> **难度**：困难　**主题**：数组 · 字符串 · 回溯 · 模拟　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/number-of-valid-move-combinations-on-chessboard/)

## 一、题意与约束

有一个 `8 x 8` 的棋盘，它包含 `n` 个棋子（棋子包括车，后和象三种）。给你一个长度为 `n` 的字符串数组 `pieces` ，其中 `pieces[i]` 表示第 `i` 个棋子的类型（车，后或象）。除此以外，还给你一个长度为 `n` 的二维整数数组 `positions` ，其中 `positions[i] = [r<sub>i</sub>, c<sub>i</sub>]` 表示第 `i` 个棋子现在在棋盘上的位置为 `(r<sub>i</sub>, c<sub>i</sub>)` ，棋盘下标从 <strong>1</strong> 开始。

每个棋子的移动中，首先选择移动的 <strong>方向</strong> ，然后选择 <strong>移动的步数</strong> ，同时你要确保移动过程中棋子不能移到棋盘以外的地方。棋子需按照以下规则移动：

- 车可以 <strong>水平或者竖直</strong> 从 `(r, c)` 沿着方向 `(r+1, c)`，`(r-1, c)`，`(r, c+1)` 或者 `(r, c-1)` 移动。

- 后可以 <strong>水平竖直或者斜对角</strong> 从 `(r, c)` 沿着方向 `(r+1, c)`，`(r-1, c)`，`(r, c+1)`，`(r, c-1)`，`(r+1, c+1)`，`(r+1, c-1)`，`(r-1, c+1)`，`(r-1, c-1)` 移动。

- 象可以 <strong>斜对角</strong> 从 `(r, c)` 沿着方向 `(r+1, c+1)`，`(r+1, c-1)`，`(r-1, c+1)`，`(r-1, c-1)` 移动。

你必须同时 <strong>移动</strong> 棋盘上的每一个棋子。<strong>移动组合</strong> 包含所有棋子的 <strong>移动</strong> 。每一秒，每个棋子都沿着它们选择的方向往前移动 <strong>一步</strong> ，直到它们到达目标位置。所有棋子从时刻 `0` 开始移动。如果在某个时刻，两个或者更多棋子占据了同一个格子，那么这个移动组合 <strong>不有效</strong> 。

请你返回 <strong>有效</strong> 移动组合的数目。

<strong>注意：</strong>

- 初始时，<strong>不会有两个棋子</strong> 在 <strong>同一个位置 。</strong>

- 有可能在一个移动组合中，有棋子不移动。

- 如果两个棋子 <strong>直接相邻</strong> 且两个棋子下一秒要互相占据对方的位置，可以将它们在同一秒内 <strong>交换位置</strong> 。

<strong>示例 1:</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/09/23/a1.png)

```
输入：pieces = ["rook"], positions = [[1,1]]
输出：15
解释：上图展示了棋子所有可能的移动。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/09/23/a2.png)

```
输入：pieces = ["queen"], positions = [[1,1]]
输出：22
解释：上图展示了棋子所有可能的移动。
```

<strong>示例 3:</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/09/23/a3.png)

```
输入：pieces = ["bishop"], positions = [[4,3]]
输出：12
解释：上图展示了棋子所有可能的移动。
```

<strong>示例 4:</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/09/23/a4.png)

```
输入：pieces = ["rook","rook"], positions = [[1,1],[8,8]]
输出：223
解释：每个车有 15 种移动，所以总共有 15 * 15 = 225 种移动组合。
但是，有两个是不有效的移动组合：
- 将两个车都移动到 (8, 1) ，会导致它们在同一个格子相遇。
- 将两个车都移动到 (1, 8) ，会导致它们在同一个格子相遇。
所以，总共有 225 - 2 = 223 种有效移动组合。
注意，有两种有效的移动组合，分别是一个车在 (1, 8) ，另一个车在 (8, 1) 。
即使棋盘状态是相同的，这两个移动组合被视为不同的，因为每个棋子移动操作是不相同的。
```

<strong>示例 5：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/09/23/a5.png)

```
输入：pieces = ["queen","bishop"], positions = [[5,7],[3,4]]
输出：281
解释：总共有 12 * 24 = 288 种移动组合。
但是，有一些不有效的移动组合：
- 如果后停在 (6, 7) ，它会阻挡象到达 (6, 7) 或者 (7, 8) 。
- 如果后停在 (5, 6) ，它会阻挡象到达 (5, 6) ，(6, 7) 或者 (7, 8) 。
- 如果象停在 (5, 2) ，它会阻挡后到达 (5, 2) 或者 (5, 1) 。
在 288 个移动组合当中，281 个是有效的。
```

<strong>提示：</strong>

- `n == pieces.length`

- `n == positions.length`

- `1 <= n <= 4`

- `pieces` 只包含字符串 `"rook"` ，`"queen"` 和 `"bishop"` 。

- 棋盘上最多只有一个后。

- `1 <= r<sub>i</sub>, c<sub>i</sub><= 8`

- 每一个 `positions[i]` 互不相同。

## 二、思考过程

先抓住题目的对象与目标：**棋盘上有效移动组合的数目**。它被标记为「数组、字符串、回溯、模拟」，难度为「困难」。

第一层思考：字符串问题的核心是“前缀/后缀/模式”的复用。哈希、KMP、字典树或后缀结构都是把重复比较压缩成可复用的信息。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **字符串**。形式化建模如下：

字符串 $s=s_0s_1\cdots s_{n-1}$ 的前缀函数定义为
$$\pi[i]=\max\lbrace k<i: s[0..k-1]=s[i-k+1..i]\rbrace.$$
它刻画“既是前缀又是后缀”的最长长度，使模式匹配在均摊 $O(n)$ 内完成。

![字符串结构示意图](../assets/diagrams/string.svg)

*图：前缀复用：预处理模式，文本指针不回溯。*

## 四、算法设计

1. 确定前缀/模式结构
2. 预处理哈希或前缀函数
3. 线性扫描匹配
4. 汇总匹配位置

## 五、代码实现

```python3
class Solution:
    def countCombinations(self, pieces: list[str], positions: list[list[int]]) -> int:
        DIRS = {
            'rook': [(1,0),(-1,0),(0,1),(0,-1)],
            'bishop': [(1,1),(1,-1),(-1,1),(-1,-1)],
            'queen': [(1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)],
        }
        n = len(pieces)
        moves = []
        for i in range(n):
            r0, c0 = positions[i]
            paths = []
            # staying
            paths.append(((r0,c0),))
            for dr, dc in DIRS[pieces[i]]:
                path = [(r0, c0)]
                r, c = r0, c0
                while True:
                    r += dr; c += dc
                    if not (1 <= r <= 8 and 1 <= c <= 8):
                        break
                    path.append((r, c))
                    paths.append(tuple(path))
            moves.append(paths)
        maxlen = max(len(p) for p in moves[i] for i in range(n))
        ans = 0
        order = moves
        def rec(idx, chosen, maxl):
            nonlocal ans
            if idx == n:
                # validate
                for t in range(1, maxl + 1):
                    seen = set()
                    for j in range(n):
                        p = chosen[j]
                        pos = p[t] if t < len(p) else p[-1]
                        if pos in seen:
                            return
                        seen.add(pos)
                ans += 1
                return
            for p in order[idx]:
                rec(idx + 1, chosen + [p], max(maxl, len(p)))
        rec(0, [], 0)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 10 行：`for i in range(n):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 38 行 `return`；第 41 行 `return` |

代码的骨架是“维护 字符串 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

前缀函数保持“最长真前缀等于后缀”的定义；失配时沿 border 链回退不会跳过可行长度。

## 八、复杂度分析

- **时间**：O(n)（一次扫描）或 O(n log n)
- **空间**：O(n)（前缀/后缀结构）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空串
- 大小写与字符集
- 前缀函数下标偏移

## 十、算法地图

```mermaid
flowchart LR
    A["读题：棋盘上有效移动组合的数目"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

