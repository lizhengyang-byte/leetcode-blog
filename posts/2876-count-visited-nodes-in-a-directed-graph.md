---
title: "2876. 有向图访问计数"
problem_id: "2876"
slug: "count-visited-nodes-in-a-directed-graph"
difficulty: "困难"
category: "动态规划"
tags: ["深度优先搜索", "图", "拓扑排序", "记忆化", "动态规划", "Kosaraju 算法", "Tarjan 强连通分量算法"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-visited-nodes-in-a-directed-graph/"
generated: "2026-12-05"
---

# 2876. 有向图访问计数

> **难度**：困难　**主题**：深度优先搜索 · 图 · 拓扑排序 · 记忆化 · 动态规划 · Kosaraju 算法 · Tarjan 强连通分量算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-visited-nodes-in-a-directed-graph/)

## 一、题意与约束

现有一个有向图，其中包含 `n` 个节点，节点编号从 `0` 到 `n - 1` 。此外，该图还包含了 `n` 条有向边。

给你一个下标从 <strong>0</strong> 开始的数组 `edges` ，其中 `edges[i]` 表示存在一条从节点 `i` 到节点 `edges[i]` 的边。

想象在图上发生以下过程：

- 你从节点 `x` 开始，通过边访问其他节点，直到你在<strong>此过程</strong>中再次访问到之前已经访问过的节点。

返回数组 `answer` 作为答案，其中 `answer[i]` 表示如果从节点 `i` 开始执行该过程，你可以访问到的不同节点数。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/08/31/graaphdrawio-1.png)

```
输入：edges = [1,2,0,0]
输出：[3,3,3,4]
解释：从每个节点开始执行该过程，记录如下：
- 从节点 0 开始，访问节点 0 -> 1 -> 2 -> 0 。访问的不同节点数是 3 。
- 从节点 1 开始，访问节点 1 -> 2 -> 0 -> 1 。访问的不同节点数是 3 。
- 从节点 2 开始，访问节点 2 -> 0 -> 1 -> 2 。访问的不同节点数是 3 。
- 从节点 3 开始，访问节点 3 -> 0 -> 1 -> 2 -> 0 。访问的不同节点数是 4 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/08/31/graaph2drawio.png)

```
输入：edges = [1,2,3,4,0]
输出：[5,5,5,5,5]
解释：无论从哪个节点开始，在这个过程中，都可以访问到图中的每一个节点。
```

<strong>提示：</strong>

- `n == edges.length`

- `2 <= n <= 10⁵`

- `0 <= edges[i] <= n - 1`

- `edges[i] != i`

## 二、思考过程

先抓住题目的对象与目标：**有向图访问计数**。它被标记为「深度优先搜索、图、拓扑排序、记忆化」，难度为「困难」。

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
    def countVisitedNodes(self, edges: List[int]) -> List[int]:
        n = len(edges)
        done = [False] * n
        ans = [0] * n
        for s0 in range(n):
            if done[s0]:
                continue
            path = []
            pos = {}
            u = s0
            while not done[u] and u not in pos:
                pos[u] = len(path)
                path.append(u)
                u = edges[u]
            if done[u]:
                base = ans[u] + 1
                for i in range(len(path) - 1, -1, -1):
                    ans[path[i]] = base + (len(path) - 1 - i)
            else:
                st = pos[u]
                clen = len(path) - st
                for i in range(st, len(path)):
                    ans[path[i]] = clen
                extra = 0
                for i in range(st - 1, -1, -1):
                    extra += 1
                    ans[path[i]] = clen + extra
            for v in path:
                done[v] = True
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 7 行：`for s0 in range(n):` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 32 行 `return ans` |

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
    A["读题：有向图访问计数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

