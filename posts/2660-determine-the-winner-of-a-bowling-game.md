---
title: "2660. 保龄球游戏的获胜者"
problem_id: "2660"
slug: "determine-the-winner-of-a-bowling-game"
difficulty: "简单"
category: "矩阵与网格"
tags: ["数组", "模拟"]
language: "Python 3"
source: "https://leetcode.cn/problems/determine-the-winner-of-a-bowling-game/"
generated: "2026-12-05"
---

# 2660. 保龄球游戏的获胜者

> **难度**：简单　**主题**：数组 · 模拟　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/determine-the-winner-of-a-bowling-game/)

## 一、题意与约束

给你两个下标从 <strong>0</strong> 开始的整数数组 `player1` 和 `player2` ，分别表示玩家 1 和玩家 2 击中的瓶数。

保龄球比赛由 `n` 轮组成，每轮的瓶数恰好为 `10` 。

假设玩家在第 `i` 轮中击中 `x<sub>i</sub>` 个瓶子。玩家第 `i` 轮的价值为：

- 如果玩家在该轮的前两轮的任何一轮中击中了 `10` 个瓶子，则为 `2x<sub>i</sub>` 。

- 否则，为 `x<sub>i</sub>` 。

玩家的得分是其 `n` 轮价值的总和。

返回

- 如果玩家 1 的得分高于玩家 2 的得分，则为 `1` ；

- 如果玩家 2 的得分高于玩家 1 的得分，则为 `2` ；

- 如果平局，则为 `0` 。

<strong>示例 1：</strong>

<strong>输入：</strong>player1 = [5,10,3,2], player2 = [6,5,7,3]

<strong>输出：</strong>1

<strong>解释：</strong>

玩家 1 的分数为 5 + 10 + 2*3 + 2*2 = 25。

玩家 2 的分数为 6 + 5 + 7 + 3 = 21。

<strong>示例 2：</strong>

<strong>输入：</strong>player1 = [3,5,7,6], player2 = [8,10,10,2]

<strong>输出：</strong>2

<strong>解释：</strong>

玩家 1 的分数为 3 + 5 + 7 + 6 = 21。

玩家 2 的分数为 8 + 10 + 2*10 + 2*2 = 42。

<strong>示例 3：</strong>

<strong>输入：</strong>player1 = [2,3], player2 = [4,1]

<strong>输出：</strong>0

<strong>解释：</strong>

玩家 1 的分数为 2 + 3 = 5。

玩家 2 的分数为 4 + 1 = 5。

<strong>示例 4：</strong>

<strong>输入：</strong>player1 = [1,1,1,10,10,10,10], player2 = [10,10,10,10,1,1,1]

<strong>输出：</strong>2

<strong>解释：</strong>

玩家 1 的分数为 1 + 1 + 1 + 10 + 2*10 + 2*10 + 2*10 = 73。

玩家 2 的分数为 is 10 + 2*10 + 2*10 + 2*10 + 2*1 + 2*1 + 1 = 75。

<strong>提示：</strong>

- `n == player1.length == player2.length`

- `1 <= n <= 1000`

- `0 <= player1[i], player2[i] <= 10`

## 二、思考过程

先抓住题目的对象与目标：**保龄球游戏的获胜者**。它被标记为「数组、模拟」，难度为「简单」。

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
    def isWinner(self, player1, player2):
        def score(p):
            s = 0
            for i, x in enumerate(p):
                double = (i >= 1 and p[i-1] == 10) or (i >= 2 and p[i-2] == 10)
                s += 2*x if double else x
            return s
        a, b = score(player1), score(player2)
        return 1 if a > b else (2 if b > a else 0)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 5 行：`for i, x in enumerate(p):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 8 行 `return s`；第 10 行 `return 1 if a > b else (2 if b > a else 0)` |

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
    A["读题：保龄球游戏的获胜者"] --> B["抽象：矩阵与网格"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **矩阵与网格** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

