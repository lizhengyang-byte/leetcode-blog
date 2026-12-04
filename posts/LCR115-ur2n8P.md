---
title: "LCR 115. 序列重建"
problem_id: "LCR 115"
slug: "ur2n8P"
difficulty: "中等"
category: "图论"
tags: ["图", "拓扑排序", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/ur2n8P/"
generated: "2026-12-04"
---

# LCR 115. 序列重建

> **难度**：中等　**主题**：图 · 拓扑排序 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/ur2n8P/)

## 一、题意与约束

给定一个长度为 `n` 的整数数组 `nums` ，其中 `nums` 是范围为 `[1，n]` 的整数的排列。还提供了一个 2D 整数数组 `sequences` ，其中 `sequences[i]` 是 `nums` 的子序列。

检查 `nums` 是否是唯一的最短 <strong>超序列</strong> 。最短 <strong>超序列</strong> 是 <strong>长度最短</strong> 的序列，并且所有序列 `sequences[i]` 都是它的子序列。对于给定的数组 `sequences` ，可能存在多个有效的 <strong>超序列</strong> 。

- 例如，对于 `sequences = [[1,2],[1,3]]` ，有两个最短的 <strong>超序列</strong> ，`[1,2,3]` 和 `[1,3,2]` 。

- 而对于 `sequences = [[1,2],[1,3],[1,2,3]]` ，唯一可能的最短 <strong>超序列</strong> 是 `[1,2,3]` 。`[1,2,3,4]` 是可能的超序列，但不是最短的。

<em>如果`nums`是序列的唯一最短<strong>超序列</strong>，则返回`true`，否则返回`false`。</em>

<strong>子序列</strong> 是一个可以通过从另一个序列中删除一些元素或不删除任何元素，而不改变其余元素的顺序的序列。

<strong>示例 1：</strong>

```
输入：nums = [1,2,3], sequences = [[1,2],[1,3]]
输出：false
解释：有两种可能的超序列：[1,2,3]和[1,3,2]。
序列 [1,2] 是[1,2,3]和[1,3,2]的子序列。
序列 [1,3] 是[1,2,3]和[1,3,2]的子序列。
因为 nums 不是唯一最短的超序列，所以返回false。
```

<strong>示例 2：</strong>

```
输入：nums = [1,2,3], sequences = [[1,2]]
输出：false
解释：最短可能的超序列为 [1,2]。
序列 [1,2] 是它的子序列：[1,2]。
因为 nums 不是最短的超序列，所以返回false。
```

<strong>示例 3：</strong>

```
输入：nums = [1,2,3], sequences = [[1,2],[1,3],[2,3]]
输出：true
解释：最短可能的超序列为[1,2,3]。
序列 [1,2] 是它的一个子序列：[1,2,3]。
序列 [1,3] 是它的一个子序列：[1,2,3]。
序列 [2,3] 是它的一个子序列：[1,2,3]。
因为 nums 是唯一最短的超序列，所以返回true。
```

<strong>提示：</strong>

- `n == nums.length`

- `1 <= n <= 10⁴`

- `nums` 是 `[1, n]` 范围内所有整数的排列

- `1 <= sequences.length <= 10⁴`

- `1 <= sequences[i].length <= 10⁴`

- `1 <= sum(sequences[i].length) <= 10⁵`

- `1 <= sequences[i][j] <= n`

- `sequences` 的所有数组都是 <strong>唯一</strong>的

- `sequences[i]` 是 `nums` 的一个子序列

注意：本题与主站 444 题相同：[https://leetcode.cn/problems/sequence-reconstruction/](https://leetcode.cn/problems/sequence-reconstruction/)

## 二、思考过程

先抓住题目的对象与目标：**序列重建**。它被标记为「图、拓扑排序、数组」，难度为「中等」。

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
from collections import defaultdict, deque

class Solution:
    def sequenceReconstruction(self, nums: list, sequences: list) -> bool:
        n = len(nums)
        indeg = [0] * (n + 1)
        adj = defaultdict(set)
        for seq in sequences:
            for i in range(len(seq) - 1):
                u, v = seq[i], seq[i + 1]
                if v not in adj[u]:
                    adj[u].add(v)
                    indeg[v] += 1
        q = deque(i for i in range(1, n + 1) if indeg[i] == 0)
        order = []
        while q:
            if len(q) != 1:
                return False
            u = q.popleft()
            order.append(u)
            for v in adj[u]:
                indeg[v] -= 1
                if indeg[v] == 0:
                    q.append(v)
        return order == nums

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 8 行：`for seq in sequences:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 18 行 `return False`；第 25 行 `return order == nums` |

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
    A["读题：序列重建"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

