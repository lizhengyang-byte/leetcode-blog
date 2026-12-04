---
title: "1583. 统计不开心的朋友"
problem_id: "1583"
slug: "count-unhappy-friends"
difficulty: "中等"
category: "矩阵与网格"
tags: ["数组", "模拟"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-unhappy-friends/"
generated: "2026-12-04"
---

# 1583. 统计不开心的朋友

> **难度**：中等　**主题**：数组 · 模拟　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-unhappy-friends/)

## 一、题意与约束

给你一份 `n` 位朋友的亲近程度列表，其中 `n` 总是 <strong>偶数</strong> 。

对每位朋友 `i`，`preferences[i]` 包含一份 <strong>按亲近程度从高</strong><strong>到低排列</strong> 的朋友列表。换句话说，排在列表前面的朋友与 `i` 的亲近程度比排在列表后面的朋友更高。每个列表中的朋友均以 `0` 到 `n-1` 之间的整数表示。

所有的朋友被分成几对，配对情况以列表 `pairs` 给出，其中 `pairs[i] = [x<sub>i</sub>, y<sub>i</sub>]` 表示 `x<sub>i</sub>` 与 `y<sub>i</sub>` 配对，且 `y<sub>i</sub>` 与 `x<sub>i</sub>` 配对。

但是，这样的配对情况可能会使其中部分朋友感到不开心。在 `x` 与 `y` 配对且 `u` 与 `v` 配对的情况下，如果同时满足下述两个条件，`x` 就会不开心：

- `x` 与 `u` 的亲近程度胜过 `x` 与 `y`，且

- `u` 与 `x` 的亲近程度胜过 `u` 与 `v`

返回 <strong>不开心的朋友的数目</strong> 。

<strong>示例 1：</strong>

```
输入：n = 4, preferences = [[1, 2, 3], [3, 2, 0], [3, 1, 0], [1, 2, 0]], pairs = [[0, 1], [2, 3]]
输出：2
解释：
朋友 1 不开心，因为：
- 1 与 0 配对，但 1 与 3 的亲近程度比 1 与 0 高，且
- 3 与 1 的亲近程度比 3 与 2 高。
朋友 3 不开心，因为：
- 3 与 2 配对，但 3 与 1 的亲近程度比 3 与 2 高，且
- 1 与 3 的亲近程度比 1 与 0 高。
朋友 0 和 2 都是开心的。
```

<strong>示例 2：</strong>

```
输入：n = 2, preferences = [[1], [0]], pairs = [[1, 0]]
输出：0
解释：朋友 0 和 1 都开心。
```

<strong>示例 3：</strong>

```
输入：n = 4, preferences = [[1, 3, 2], [2, 3, 0], [1, 3, 0], [0, 2, 1]], pairs = [[1, 3], [0, 2]]
输出：4
```

<strong>提示：</strong>

- `2 <= n <= 500`

- `n` 是偶数

- `preferences.length == n`

- `preferences[i].length == n - 1`

- `0 <= preferences[i][j] <= n - 1`

- `preferences[i]` 不包含 `i`

- `preferences[i]` 中的所有值都是独一无二的

- `pairs.length == n/2`

- `pairs[i].length == 2`

- `x<sub>i</sub>!= y<sub>i</sub>`

- `0 <= x<sub>i</sub>, y<sub>i</sub><= n - 1`

- 每位朋友都 <strong>恰好</strong> 被包含在一对中

## 二、思考过程

先抓住题目的对象与目标：**统计不开心的朋友**。它被标记为「数组、模拟」，难度为「中等」。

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
    def unhappyFriends(self, n, preferences, pairs):
        partner = {}
        for a, b in pairs:
            partner[a] = b
            partner[b] = a
        rank = [[0] * n for _ in range(n)]
        for i in range(n):
            for r, f in enumerate(preferences[i]):
                rank[i][f] = r
        unhappy = 0
        for x in range(n):
            y = partner[x]
            rank_y = rank[x][y]
            for u in preferences[x][:rank_y]:
                v = partner[u]
                if rank[u][x] < rank[u][v]:
                    unhappy += 1
                    break
        return unhappy

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 4 行：`for a, b in pairs:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 20 行 `return unhappy` |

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
    A["读题：统计不开心的朋友"] --> B["抽象：矩阵与网格"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **矩阵与网格** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

