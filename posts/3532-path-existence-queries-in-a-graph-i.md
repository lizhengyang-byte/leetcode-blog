---
title: "3532. 针对图的路径存在性查询 I"
problem_id: "3532"
slug: "path-existence-queries-in-a-graph-i"
difficulty: "中等"
category: "图论"
tags: ["并查集", "图", "数组", "哈希表", "二分查找"]
language: "Python 3"
source: "https://leetcode.cn/problems/path-existence-queries-in-a-graph-i/"
generated: "2026-12-04"
---

# 3532. 针对图的路径存在性查询 I

> **难度**：中等　**主题**：并查集 · 图 · 数组 · 哈希表 · 二分查找　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/path-existence-queries-in-a-graph-i/)

## 一、题意与约束

给你一个整数 `n`，表示图中的节点数量，这些节点按从 `0` 到 `n - 1` 编号。

同时给你一个长度为 `n` 的整数数组 `nums`，该数组按 <strong>非递减</strong>顺序排序，以及一个整数 `maxDiff`。

如果满足 `|nums[i] - nums[j]| <= maxDiff`（即 `nums[i]` 和 `nums[j]` 的 <strong>绝对差</strong>至多为 `maxDiff`），则节点 `i` 和节点 `j` 之间存在一条 <strong>无向边</strong>。

此外，给你一个二维整数数组 `queries`。对于每个 `queries[i] = [u<sub>i</sub>, v<sub>i</sub>]`，需要判断节点 `u<sub>i</sub>` 和 `v<sub>i</sub>` 之间是否存在路径。

返回一个布尔数组 `answer`，其中 `answer[i]` 等于 `true` 表示在第 `i` 个查询中节点 `u<sub>i</sub>` 和 `v<sub>i</sub>` 之间存在路径，否则为 `false`。

<strong>示例 1：</strong>

<strong>输入:</strong> n = 2, nums = [1,3], maxDiff = 1, queries = [[0,0],[0,1]]

<strong>输出:</strong> [true,false]

<strong>解释:</strong>

- 查询 `[0,0]`：节点 0 有一条到自己的显然路径。

- 查询 `[0,1]`：节点 0 和节点 1 之间没有边，因为 `|nums[0] - nums[1]| = |1 - 3| = 2`，大于 `maxDiff`。

- 因此，在处理完所有查询后，最终答案为 `[true, false]`。

<strong>示例 2：</strong>

<strong>输入:</strong> n = 4, nums = [2,5,6,8], maxDiff = 2, queries = [[0,1],[0,2],[1,3],[2,3]]

<strong>输出:</strong> [false,false,true,true]

<strong>解释:</strong>

生成的图如下：

![题面示意图](https://pic.leetcode.cn/1745660506-eNVQtC-screenshot-2025-03-26-at-122249.png)

- 查询 `[0,1]`：节点 0 和节点 1 之间没有边，因为 `|nums[0] - nums[1]| = |2 - 5| = 3`，大于 `maxDiff`。

- 查询 `[0,2]`：节点 0 和节点 2 之间没有边，因为 `|nums[0] - nums[2]| = |2 - 6| = 4`，大于 `maxDiff`。

- 查询 `[1,3]`：节点 1 和节点 3 之间存在路径通过节点 2，因为 `|nums[1] - nums[2]| = |5 - 6| = 1` 和 `|nums[2] - nums[3]| = |6 - 8| = 2`，都小于等于 `maxDiff`。

- 查询 `[2,3]`：节点 2 和节点 3 之间有一条边，因为 `|nums[2] - nums[3]| = |6 - 8| = 2`，等于 `maxDiff`。

- 因此，在处理完所有查询后，最终答案为 `[false, false, true, true]`。

<strong>提示：</strong>

- `1 <= n == nums.length <= 10⁵`

- `0 <= nums[i] <= 10⁵`

- `nums` 按 <strong>非递减</strong>顺序排序。

- `0 <= maxDiff <= 10⁵`

- `1 <= queries.length <= 10⁵`

- `queries[i] == [u<sub>i</sub>, v<sub>i</sub>]`

- `0 <= u<sub>i</sub>, v<sub>i</sub>< n`

## 二、思考过程

先抓住题目的对象与目标：**针对图的路径存在性查询 I**。它被标记为「并查集、图、数组、哈希表」，难度为「中等」。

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
    def pathExistenceQueries(self, n: int, nums: List[int], maxDiff: int, queries: List[List[int]]) -> List[bool]:
        p = list(range(n))
        def find(a):
            while p[a] != a:
                p[a] = p[p[a]]
                a = p[a]
            return a
        for i in range(1, n):
            if nums[i] - nums[i - 1] <= maxDiff:
                a, b = find(i - 1), find(i)
                if a != b:
                    p[a] = b
        return [find(u) == find(v) for u, v in queries]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 5 行：`while p[a] != a:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 8 行 `return a`；第 14 行 `return [find(u) == find(v) for u, v in queries]` |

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
    A["读题：针对图的路径存在性查询 I"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

