---
title: "3965. 任务完成时间 I"
problem_id: "3965"
slug: "finish-time-of-tasks-i"
difficulty: "中等"
category: "动态规划"
tags: ["树", "深度优先搜索", "数组", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/finish-time-of-tasks-i/"
generated: "2026-12-05"
---

# 3965. 任务完成时间 I

> **难度**：中等　**主题**：树 · 深度优先搜索 · 数组 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/finish-time-of-tasks-i/)

## 一、题意与约束

给你一个整数 `n`，表示项目中的任务数量，编号从 0 到 `n - 1`。这些任务以任务 0 为根的 <strong>树</strong>的形式连接。这由一个长度为 `n - 1` 的二维整数数组 `edges` 表示，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>]` 表示任务 `u<sub>i</sub>` 是任务 `v<sub>i</sub>` 的父节点。

同时给你一个长度为 `n` 的数组 `baseTime`，其中 `baseTime[i]` 表示完成任务 `i` 所需的时间。

每个任务的 <strong>完成时间</strong> 计算如下：

- 叶子任务：完成时间为 `baseTime[i]`。

- 非叶子任务：

- 令 `earliest` 为其子节点中的 <strong>最小</strong> 完成时间，`latest` 为其子节点中的 <strong>最大</strong> 完成时间。

- 令 `ownDuration` 为 `(latest - earliest) + baseTime[i]`。

- 任务 `i` 的完成时间为 `latest + ownDuration`。

返回根任务 0 的完成时间。

<strong>示例 1：</strong>

<strong>输入：</strong> n = 3, edges = [[0,1],[1,2]], baseTime = [9,5,3]

<strong>输出：</strong> 17

<strong>解释：</strong>

 0 9 1 5 2 3 

- 任务 2 是叶子节点，因此其完成时间为 `baseTime[2] = 3`。

- 任务 1 有一个子任务 2：

- `earliest = latest = 3`

- `ownDuration = (latest - earliest) + baseTime[1] = 5`

- 任务 1 的完成时间为 `3 + 5 = 8`

- 任务 0 有一个完成时间为 8 的子任务：

- `earliest = latest = 8`

- `ownDuration = (latest - earliest) + baseTime[0] = 9`

- 任务 0 的完成时间为 `8 + 9 = 17`

<strong>示例 2：</strong>

<strong>输入：</strong> n = 3, edges = [[0,1],[0,2]], baseTime = [4,7,6]

<strong>输出：</strong> 12

<strong>解释：</strong>

 0 4 1 7 2 6 

- 任务 1 是叶子节点，因此其完成时间为 `baseTime[1] = 7`。

- 任务 2 是叶子节点，因此其完成时间为 `baseTime[2] = 6`。

- 任务 0 有两个子任务，完成时间分别为 7 和 6：

- `earliest = 6`, `latest = 7`

- `ownDuration = (latest - earliest) + baseTime[0] = (7 - 6) + 4 = 5`

- 任务 0 的完成时间为 `latest + ownDuration = 7 + 5 = 12`

<strong>示例 3：</strong>

<strong>输入：</strong> n = 4, edges = [[0,1],[0,2],[2,3]], baseTime = [5,8,2,1]

<strong>输出：</strong> 18

<strong>解释：</strong>

- 任务 1 是叶子节点，因此其完成时间为 `baseTime[1] = 8`。

- 任务 3 是叶子节点，因此其完成时间为 `baseTime[3] = 1`。

- 任务 2 有一个子任务 3：

- `earliest = latest = 1`

- `ownDuration = (latest - earliest) + baseTime[2] = 0 + 2 = 2`

- 任务 2 的完成时间为 `latest + ownDuration = 1 + 2 = 3`

- 任务 0 有两个子任务，完成时间分别为 8 和 3：

- `earliest = 3`, `latest = 8`

- `ownDuration = (latest - earliest) + baseTime[0] = (8 - 3) + 5 = 10`

- 任务 0 的完成时间为 `latest + ownDuration = 8 + 10 = 18`

<strong>提示：</strong>

- `1 <= n <= 10⁵`

- `edges.length = n - 1`

- `edges[i] == [u<sub>i</sub>, v<sub>i</sub>]`

- `0 <= u<sub>i</sub>, v<sub>i</sub><= n - 1`

- `u<sub>i</sub>!= v<sub>i</sub>`

- 输入保证 `edges` 表示一棵有效的树。

- `baseTime.length == n`

- `1 <= baseTime[i] <= 10⁵`

- 每个任务的完成时间保证小于 `2⁵³`。

## 二、思考过程

先抓住题目的对象与目标：**任务完成时间 I**。它被标记为「树、深度优先搜索、数组、动态规划」，难度为「中等」。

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
from typing import List

class Solution:
    def finishTime(self, n: int, edges: List[List[int]], baseTime: List[int]) -> int:
        children = [[] for _ in range(n)]
        for u, v in edges: children[u].append(v)
        order = []; stack = [0]
        while stack:
            u = stack.pop(); order.append(u)
            stack.extend(children[u])
        res = [0] * n
        for u in reversed(order):
            if not children[u]:
                res[u] = baseTime[u]
            else:
                ts = [res[c] for c in children[u]]
                earliest, latest = min(ts), max(ts)
                res[u] = latest + (latest - earliest) + baseTime[u]
        return res[0]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 5 行：`children = [[] for _ in range(n)]` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 栈保存待处理状态 |
| 返回 | 第 19 行 `return res[0]` |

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
    A["读题：任务完成时间 I"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

