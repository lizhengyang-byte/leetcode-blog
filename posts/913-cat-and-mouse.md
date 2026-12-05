---
title: "913. 猫和老鼠"
problem_id: "913"
slug: "cat-and-mouse"
difficulty: "困难"
category: "动态规划"
tags: ["图", "拓扑排序", "记忆化", "Minimax", "数学", "动态规划", "博弈论", "零和博弈"]
language: "Python 3"
source: "https://leetcode.cn/problems/cat-and-mouse/"
generated: "2026-12-05"
---

# 913. 猫和老鼠

> **难度**：困难　**主题**：图 · 拓扑排序 · 记忆化 · Minimax · 数学 · 动态规划 · 博弈论 · 零和博弈　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/cat-and-mouse/)

## 一、题意与约束

两位玩家分别扮演猫和老鼠，在一张 <strong>无向</strong> 图上进行游戏，两人轮流行动。

图的形式是：`graph[a]` 是一个列表，由满足 `ab` 是图中的一条边的所有节点 `b` 组成。

老鼠从节点 `1` 开始，第一个出发；猫从节点 `2` 开始，第二个出发。在节点 `0` 处有一个洞。

在每个玩家的行动中，他们 <strong>必须</strong> 沿着图中与所在当前位置连通的一条边移动。例如，如果老鼠在节点 `1` ，那么它必须移动到 `graph[1]` 中的任一节点。

此外，猫无法移动到洞中（节点 `0`）。

然后，游戏在出现以下三种情形之一时结束：

- 如果猫和老鼠出现在同一个节点，猫获胜。

- 如果老鼠到达洞中，老鼠获胜。

- 如果某一位置重复出现（即，玩家的位置和移动顺序都与上一次行动相同），游戏平局。

给你一张图 `graph` ，并假设两位玩家都都以最佳状态参与游戏：

- 如果老鼠获胜，则返回 `1`；

- 如果猫获胜，则返回 `2`；

- 如果平局，则返回 `0` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2020/11/17/cat1.jpg)

```
输入：graph = [[2,5],[3],[0,4,5],[1,4,5],[2,3],[0,2,3]]
输出：0
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2020/11/17/cat2.jpg)

```
输入：graph = [[1,3],[0],[3],[0,2]]
输出：1
```

<strong>提示：</strong>

- `3 <= graph.length <= 50`

- `1 <= graph[i].length < graph.length`

- `0 <= graph[i][j] < graph.length`

- `graph[i][j] != i`

- `graph[i]` 互不相同

- 猫和老鼠在游戏中总是可以移动

## 二、思考过程

先抓住题目的对象与目标：**猫和老鼠**。它被标记为「图、拓扑排序、记忆化、Minimax」，难度为「困难」。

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
    def catMouseGame(self, graph):
        from collections import deque
        n = len(graph)
        res = {}
        deg = {}
        q = deque()
        for m in range(n):
            for c in range(n):
                if c == 0:
                    continue
                for t in (0, 1):
                    deg[(m, c, t)] = len(graph[m]) if t == 0 else sum(1 for x in graph[c] if x != 0)
                    if m == 0:
                        res[(m, c, t)] = 1
                        q.append((m, c, t, 1))
                    elif m == c:
                        res[(m, c, t)] = 2
                        q.append((m, c, t, 2))
        while q:
            m, c, t, r = q.popleft()
            if t == 0:
                preds = [(m, cp, 1) for cp in graph[c] if cp != 0]
            else:
                preds = [(mp, c, 0) for mp in graph[m]]
            for st in preds:
                if st in res:
                    continue
                pm, pc, pt = st
                if pt == 0:
                    if r == 1:
                        res[st] = 1
                        q.append((pm, pc, 0, 1))
                    else:
                        deg[st] -= 1
                        if deg[st] == 0:
                            res[st] = 2
                            q.append((pm, pc, 0, 2))
                else:
                    if r == 2:
                        res[st] = 2
                        q.append((pm, pc, 1, 2))
                    else:
                        deg[st] -= 1
                        if deg[st] == 0:
                            res[st] = 1
                            q.append((pm, pc, 1, 1))
        return res.get((1, 2, 0), 0)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 8 行：`for m in range(n):` |
| 分支 | 16 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 48 行 `return res.get((1, 2, 0), 0)` |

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
    A["读题：猫和老鼠"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

