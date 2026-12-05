---
title: "2076. 处理含限制条件的好友请求"
problem_id: "2076"
slug: "process-restricted-friend-requests"
difficulty: "困难"
category: "图论"
tags: ["并查集", "图"]
language: "Python 3"
source: "https://leetcode.cn/problems/process-restricted-friend-requests/"
generated: "2026-12-05"
---

# 2076. 处理含限制条件的好友请求

> **难度**：困难　**主题**：并查集 · 图　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/process-restricted-friend-requests/)

## 一、题意与约束

给你一个整数 `n` ，表示网络上的用户数目。每个用户按从 `0` 到 `n - 1` 进行编号。

给你一个下标从 <strong>0</strong> 开始的二维整数数组 `restrictions` ，其中 `restrictions[i] = [x<sub>i</sub>, y<sub>i</sub>]` 意味着用户 `x<sub>i</sub>` 和用户 `y<sub>i</sub>` <strong>不能</strong> 成为 <strong>朋友</strong> ，不管是 <strong>直接</strong> 还是通过其他用户 <strong>间接</strong> 。

最初，用户里没有人是其他用户的朋友。给你一个下标从 <strong>0</strong> 开始的二维整数数组 `requests` 表示好友请求的列表，其中 `requests[j] = [u<sub>j</sub>, v<sub>j</sub>]` 是用户 `u<sub>j</sub>` 和用户 `v<sub>j</sub>` 之间的一条好友请求。

如果 `u<sub>j</sub>` 和 `v<sub>j</sub>` 可以成为 <strong>朋友</strong> ，那么好友请求将会 <strong>成功</strong> 。每个好友请求都会按列表中给出的顺序进行处理（即，`requests[j]` 会在 `requests[j + 1]` 前）。一旦请求成功，那么对所有未来的好友请求而言， `u<sub>j</sub>` 和 `v<sub>j</sub>` 将会 <strong>成为直接朋友 。</strong>

返回一个 <strong>布尔数组</strong> `result` ，其中元素遵循此规则：如果第 `j` 个好友请求 <strong>成功</strong><em></em>，那么 `result[j]`<em></em>就是<em></em>`true`<em></em>；否则，为<em></em>`false` 。

<strong>注意：</strong>如果 `u<sub>j</sub>` 和 `v<sub>j</sub>` 已经是直接朋友，那么他们之间的请求将仍然 <strong>成功</strong> 。

<strong>示例 1：</strong>

```
输入：n = 3, restrictions = [[0,1]], requests = [[0,2],[2,1]]
输出：[true,false]
解释：
请求 0 ：用户 0 和 用户 2 可以成为朋友，所以他们成为直接朋友。 
请求 1 ：用户 2 和 用户 1 不能成为朋友，因为这会使 用户 0 和 用户 1 成为间接朋友 (1--2--0) 。
```

<strong>示例 2：</strong>

```
输入：n = 3, restrictions = [[0,1]], requests = [[1,2],[0,2]]
输出：[true,false]
解释：
请求 0 ：用户 1 和 用户 2 可以成为朋友，所以他们成为直接朋友。 
请求 1 ：用户 0 和 用户 2 不能成为朋友，因为这会使 用户 0 和 用户 1 成为间接朋友 (0--2--1) 。
```

<strong>示例 3：</strong>

```
输入：n = 5, restrictions = [[0,1],[1,2],[2,3]], requests = [[0,4],[1,2],[3,1],[3,4]]
输出：[true,false,true,false]
解释：
请求 0 ：用户 0 和 用户 4 可以成为朋友，所以他们成为直接朋友。 
请求 1 ：用户 1 和 用户 2 不能成为朋友，因为他们之间存在限制。
请求 2 ：用户 3 和 用户 1 可以成为朋友，所以他们成为直接朋友。 
请求 3 ：用户 3 和 用户 4 不能成为朋友，因为这会使 用户 0 和 用户 1 成为间接朋友 (0--4--3--1) 。
```

<strong>提示：</strong>

- `2 <= n <= 1000`

- `0 <= restrictions.length <= 1000`

- `restrictions[i].length == 2`

- `0 <= x<sub>i</sub>, y<sub>i</sub><= n - 1`

- `x<sub>i</sub>!= y<sub>i</sub>`

- `1 <= requests.length <= 1000`

- `requests[j].length == 2`

- `0 <= u<sub>j</sub>, v<sub>j</sub><= n - 1`

- `u<sub>j</sub>!= v<sub>j</sub>`

## 二、思考过程

先抓住题目的对象与目标：**处理含限制条件的好友请求**。它被标记为「并查集、图」，难度为「困难」。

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

class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        res = [(a, b) for a, b in restrictions]
        ans = []
        for u, v in requests:
            ru, rv = find(u), find(v)
            if ru == rv:
                ans.append(True)
                continue
            ok = True
            for a, b in res:
                ra, rb = find(a), find(b)
                if (ra == ru and rb == rv) or (ra == rv and rb == ru):
                    ok = False
                    break
            if ok:
                parent[ru] = rv
            ans.append(ok)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 9 行：`while parent[x] != x:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 12 行 `return x`；第 30 行 `return ans` |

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
    A["读题：处理含限制条件的好友请求"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

