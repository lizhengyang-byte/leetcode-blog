---
title: "1298. 你能从盒子里获得的最大糖果数"
problem_id: "1298"
slug: "maximum-candies-you-can-get-from-boxes"
difficulty: "困难"
category: "图论"
tags: ["广度优先搜索", "图", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-candies-you-can-get-from-boxes/"
generated: "2026-12-05"
---

# 1298. 你能从盒子里获得的最大糖果数

> **难度**：困难　**主题**：广度优先搜索 · 图 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-candies-you-can-get-from-boxes/)

## 一、题意与约束

给你 `n` 个盒子，每个盒子的格式为 `[status, candies, keys, containedBoxes]` ，其中：

- 状态字 `status[i]`：整数，如果 `box[i]` 是开的，那么是 <strong>1</strong>，否则是 <strong>0</strong>。

- 糖果数 `candies[i]`: 整数，表示 `box[i]` 中糖果的数目。

- 钥匙 `keys[i]`：数组，表示你打开 `box[i]` 后，可以得到一些盒子的钥匙，每个元素分别为该钥匙对应盒子的下标。

- 内含的盒子 `containedBoxes[i]`：整数，表示放在 `box[i]` 里的盒子所对应的下标。

给你一个整数数组 `initialBoxes`，包含你最初拥有的盒子。你可以拿走每个 <strong>已打开盒子</strong>里的所有糖果，并且可以使用其中的钥匙去开启新的盒子，并且可以使用在其中发现的其他盒子。

请你按照上述规则，返回可以获得糖果的 <strong>最大数目</strong>。

<strong>示例 1：</strong>

```
输入：status = [1,0,1,0], candies = [7,5,4,100], keys = [[],[],[1],[]], containedBoxes = [[1,2],[3],[],[]], initialBoxes = [0]
输出：16
解释：
一开始你有盒子 0 。你将获得它里面的 7 个糖果和盒子 1 和 2。
盒子 1 目前状态是关闭的，而且你还没有对应它的钥匙。所以你将会打开盒子 2 ，并得到里面的 4 个糖果和盒子 1 的钥匙。
在盒子 1 中，你会获得 5 个糖果和盒子 3 ，但是你没法获得盒子 3 的钥匙所以盒子 3 会保持关闭状态。
你总共可以获得的糖果数目 = 7 + 4 + 5 = 16 个。
```

<strong>示例 2：</strong>

```
输入：status = [1,0,0,0,0,0], candies = [1,1,1,1,1,1], keys = [[1,2,3,4,5],[],[],[],[],[]], containedBoxes = [[1,2,3,4,5],[],[],[],[],[]], initialBoxes = [0]
输出：6
解释：
你一开始拥有盒子 0 。打开它你可以找到盒子 1,2,3,4,5 和它们对应的钥匙。
打开这些盒子，你将获得所有盒子的糖果，所以总糖果数为 6 个。
```

<strong>示例 3：</strong>

```
输入：status = [1,1,1], candies = [100,1,100], keys = [[],[0,2],[]], containedBoxes = [[],[],[]], initialBoxes = [1]
输出：1
```

<strong>示例 4：</strong>

```
输入：status = [1], candies = [100], keys = [[]], containedBoxes = [[]], initialBoxes = []
输出：0
```

<strong>示例 5：</strong>

```
输入：status = [1,1,1], candies = [2,3,2], keys = [[],[],[]], containedBoxes = [[],[],[]], initialBoxes = [2,1,0]
输出：7
```

<strong>提示：</strong>

- `1 <= status.length <= 1000`

- `status.length == candies.length == keys.length == containedBoxes.length == n`

- `status[i]` 要么是 `0` 要么是 `1` 。

- `1 <= candies[i] <= 1000`

- `0 <= keys[i].length <= status.length`

- `0 <= keys[i][j] < status.length`

- `keys[i]` 中的值都是互不相同的。

- `0 <= containedBoxes[i].length <= status.length`

- `0 <= containedBoxes[i][j] < status.length`

- `containedBoxes[i]` 中的值都是互不相同的。

- 每个盒子最多被一个盒子包含。

- `0 <= initialBoxes.length <= status.length`

- `0 <= initialBoxes[i] < status.length`

## 二、思考过程

先抓住题目的对象与目标：**你能从盒子里获得的最大糖果数**。它被标记为「广度优先搜索、图、数组」，难度为「困难」。

第一层思考：把元素间关系写成边，问题就从“枚举组合”转为“在图上传播信息”。先确认是有向/无向、带权/无权，再选择遍历、最短路或连通性工具。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **图论**。形式化建模如下：

图 $G=(V,E)$，边权 $w:E\to\mathbb{R}$。BFS 按层扩展，满足
$$dist[v]=dist[u]+1,\quad (u,v)\in E,$$
得到无权图最短路；带权非负边使用 Dijkstra 的松弛
$$dist[v]=\min(dist[v],dist[u]+w(u,v)).$$
连通分量则等价于顶点集上的等价关系。

![图论结构示意图](../assets/diagrams/graph.svg)

*图：图模型：顶点是对象，边是关系或代价。*

## 四、算法设计

1. 建图并确定边权
2. 选择 BFS/DFS/最短路
3. 维护距离或访问标记
4. 汇总连通块或目标点

## 五、代码实现

```python3
class Solution:
    def maxCandies(self, status, candies, keys, containedBoxes, initialBoxes):
        from collections import deque
        have = set(initialBoxes)
        opened = set()
        q = deque(initialBoxes)
        total = 0
        while q:
            b = q.popleft()
            if b in opened or status[b] != 1:
                continue
            opened.add(b)
            total += candies[b]
            for key in keys[b]:
                if status[key] != 1:
                    status[key] = 1
                    if key in have and key not in opened:
                        q.append(key)
            for box in containedBoxes[b]:
                have.add(box)
                if box not in opened:
                    q.append(box)
        return total

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 8 行：`while q:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 23 行 `return total` |

代码的骨架是“维护 图论 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

BFS 按距离分层，首次到达即最短；Dijkstra 每次取出当前最小未确定点，非负边保证其距离不再被改进。

## 八、复杂度分析

- **时间**：O(|V| + |E|)（BFS/DFS）或 O(|E| log |V|)（最短路）
- **空间**：O(|V| + |E|)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 重边与自环
- 节点编号 0/1 基准
- 非连通图

## 十、算法地图

```mermaid
flowchart LR
    A["读题：你能从盒子里获得的最大糖果数"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

