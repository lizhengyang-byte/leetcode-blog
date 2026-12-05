---
title: "2092. 找出知晓秘密的所有专家"
problem_id: "2092"
slug: "find-all-people-with-secret"
difficulty: "困难"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "并查集", "图", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-all-people-with-secret/"
generated: "2026-12-05"
---

# 2092. 找出知晓秘密的所有专家

> **难度**：困难　**主题**：深度优先搜索 · 广度优先搜索 · 并查集 · 图 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-all-people-with-secret/)

## 一、题意与约束

给你一个整数 `n` ，表示有 `n` 个专家从 `0` 到 `n - 1` 编号。另外给你一个下标从 0 开始的二维整数数组 `meetings` ，其中 `meetings[i] = [x<sub>i</sub>, y<sub>i</sub>, time<sub>i</sub>]` 表示专家 `x<sub>i</sub>` 和专家 `y<sub>i</sub>` 在时间 `time<sub>i</sub>` 要开一场会。一个专家可以同时参加 <strong>多场会议</strong> 。最后，给你一个整数 `firstPerson` 。

专家 `0` 有一个 <strong>秘密</strong> ，最初，他在时间 `0` 将这个秘密分享给了专家 `firstPerson` 。接着，这个秘密会在每次有知晓这个秘密的专家参加会议时进行传播。更正式的表达是，每次会议，如果专家 `x<sub>i</sub>` 在时间 `time<sub>i</sub>` 时知晓这个秘密，那么他将会与专家 `y<sub>i</sub>` 分享这个秘密，反之亦然。

秘密共享是 <strong>瞬时发生</strong> 的。也就是说，在同一时间，一个专家不光可以接收到秘密，还能在其他会议上与其他专家分享。

在所有会议都结束之后，返回所有知晓这个秘密的专家列表。你可以按 <strong>任何顺序</strong> 返回答案。

<strong>示例 1：</strong>

```
输入：n = 6, meetings = [[1,2,5],[2,3,8],[1,5,10]], firstPerson = 1
输出：[0,1,2,3,5]
解释：
时间 0 ，专家 0 将秘密与专家 1 共享。
时间 5 ，专家 1 将秘密与专家 2 共享。
时间 8 ，专家 2 将秘密与专家 3 共享。
时间 10 ，专家 1 将秘密与专家 5 共享。
因此，在所有会议结束后，专家 0、1、2、3 和 5 都将知晓这个秘密。
```

<strong>示例 2：</strong>

```
输入：n = 4, meetings = [[3,1,3],[1,2,2],[0,3,3]], firstPerson = 3
输出：[0,1,3]
解释：
时间 0 ，专家 0 将秘密与专家 3 共享。
时间 2 ，专家 1 与专家 2 都不知晓这个秘密。
时间 3 ，专家 3 将秘密与专家 0 和专家 1 共享。
因此，在所有会议结束后，专家 0、1 和 3 都将知晓这个秘密。
```

<strong>示例 3：</strong>

```
输入：n = 5, meetings = [[3,4,2],[1,2,1],[2,3,1]], firstPerson = 1
输出：[0,1,2,3,4]
解释：
时间 0 ，专家 0 将秘密与专家 1 共享。
时间 1 ，专家 1 将秘密与专家 2 共享，专家 2 将秘密与专家 3 共享。
注意，专家 2 可以在收到秘密的同一时间分享此秘密。
时间 2 ，专家 3 将秘密与专家 4 共享。
因此，在所有会议结束后，专家 0、1、2、3 和 4 都将知晓这个秘密。
```

<strong>提示：</strong>

- `2 <= n <= 10⁵`

- `1 <= meetings.length <= 10⁵`

- `meetings[i].length == 3`

- `0 <= x<sub>i</sub>, y<sub>i</sub><= n - 1`

- `x<sub>i</sub>!= y<sub>i</sub>`

- `1 <= time<sub>i</sub><= 10⁵`

- `1 <= firstPerson <= n - 1`

## 二、思考过程

先抓住题目的对象与目标：**找出知晓秘密的所有专家**。它被标记为「深度优先搜索、广度优先搜索、并查集、图」，难度为「困难」。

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

from typing import List
from collections import defaultdict, deque

class Solution:
    def findAllPeople(self, n: int, meetings: List[List[int]], firstPerson: int) -> List[int]:
        meetings.sort(key=lambda x: x[2])
        secret = [False] * n
        secret[0] = True
        secret[firstPerson] = True
        m = len(meetings)
        i = 0
        while i < m:
            j = i
            while j < m and meetings[j][2] == meetings[i][2]:
                j += 1
            adj = defaultdict(list)
            for k in range(i, j):
                x, y, _ = meetings[k]
                adj[x].append(y)
                adj[y].append(x)
            q = deque(v for v in adj if secret[v])
            while q:
                u = q.popleft()
                for w in adj[u]:
                    if not secret[w]:
                        secret[w] = True
                        q.append(w)
            i = j
        return [v for v in range(n) if secret[v]]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 5 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 13 行：`while i < m:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 30 行 `return [v for v in range(n) if secret[v]]` |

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
    A["读题：找出知晓秘密的所有专家"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

