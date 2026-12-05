---
title: "3552. 网格传送门旅游"
problem_id: "3552"
slug: "grid-teleportation-traversal"
difficulty: "中等"
category: "哈希表"
tags: ["广度优先搜索", "数组", "哈希表", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/grid-teleportation-traversal/"
generated: "2026-12-05"
---

# 3552. 网格传送门旅游

> **难度**：中等　**主题**：广度优先搜索 · 数组 · 哈希表 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/grid-teleportation-traversal/)

## 一、题意与约束

给你一个大小为 `m x n` 的二维字符网格 `matrix`，用字符串数组表示，其中 `matrix[i][j]` 表示第 `i` 行和第 `j` 列处的单元格。每个单元格可以是以下几种字符之一：

- `'.'` 表示一个空单元格。

- `'#'` 表示一个障碍物。

- 一个大写字母（`'A'` 到 `'Z'`）表示一个传送门。

你从左上角单元格 `(0, 0)` 出发，目标是到达右下角单元格 `(m - 1, n - 1)`。你可以从当前位置移动到相邻的单元格（上、下、左、右），移动后的单元格必须在网格边界内且不是障碍物<strong>。</strong>

如果你踏入一个包含传送门字母的单元格，并且你之前没有使用过该传送门字母，你可以立即传送到网格中另一个具有相同字母的单元格。这次传送不计入移动次数，但每个字母对应的传送门在旅程中 <strong>最多</strong>只能使用一次。

返回到达右下角单元格所需的 <strong>最少</strong>移动次数。如果无法到达目的地，则返回 `-1`。

<strong>示例 1：</strong>

<strong>输入：</strong> matrix = ["A..",".A.","..."]

<strong>输出：</strong> 2

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/03/15/example04140.png)

- 在第一次移动之前，从 `(0, 0)` 传送到 `(1, 1)`。

- 第一次移动，从 `(1, 1)` 移动到 `(1, 2)`。

- 第二次移动，从 `(1, 2)` 移动到 `(2, 2)`。

<strong>示例 2：</strong>

<strong>输入：</strong> matrix = [".#...",".#.#.",".#.#.","...#."]

<strong>输出：</strong> 13

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/03/15/ezgifcom-animated-gif-maker.gif)

<strong>提示：</strong>

- `1 <= m == matrix.length <= 10³`

- `1 <= n == matrix[i].length <= 10³`

- `matrix[i][j]` 是 `'#'`、`'.'` 或一个大写英文字母。

- `matrix[0][0]` 不是障碍物。

## 二、思考过程

先抓住题目的对象与目标：**网格传送门旅游**。它被标记为「广度优先搜索、数组、哈希表、矩阵」，难度为「中等」。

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
from collections import deque
class Solution:
    def minMoves(self, matrix: List[str]) -> int:
        m = len(matrix)
        n = len(matrix[0])
        portals = {}
        for r in range(m):
            for c in range(n):
                ch = matrix[r][c]
                if 'A' <= ch <= 'Z':
                    portals.setdefault(ch, []).append((r, c))
        used = {}
        INF = 10 ** 9
        dist = [[INF] * n for _ in range(m)]
        dq = deque()
        dist[0][0] = 0
        dq.append((0, 0))
        while dq:
            r, c = dq.popleft()
            d = dist[r][c]
            if r == m - 1 and c == n - 1:
                return d
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < m and 0 <= nc < n and matrix[nr][nc] != '#' and dist[nr][nc] > d + 1:
                    dist[nr][nc] = d + 1
                    dq.append((nr, nc))
            ch = matrix[r][c]
            if 'A' <= ch <= 'Z' and ch not in used:
                used[ch] = True
                for pr, pc in portals[ch]:
                    if dist[pr][pc] > d:
                        dist[pr][pc] = d
                        dq.appendleft((pr, pc))
        return -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 7 行：`for r in range(m):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 22 行 `return d`；第 34 行 `return -1` |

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
    A["读题：网格传送门旅游"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

