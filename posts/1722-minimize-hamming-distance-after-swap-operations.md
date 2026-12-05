---
title: "1722. 执行交换操作后的最小汉明距离"
problem_id: "1722"
slug: "minimize-hamming-distance-after-swap-operations"
difficulty: "中等"
category: "图论"
tags: ["深度优先搜索", "并查集", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimize-hamming-distance-after-swap-operations/"
generated: "2026-12-05"
---

# 1722. 执行交换操作后的最小汉明距离

> **难度**：中等　**主题**：深度优先搜索 · 并查集 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimize-hamming-distance-after-swap-operations/)

## 一、题意与约束

给你两个整数数组 `source` 和 `target` ，长度都是 `n` 。还有一个数组 `allowedSwaps` ，其中每个 `allowedSwaps[i] = [a<sub>i</sub>, b<sub>i</sub>]` 表示你可以交换数组 `source` 中下标为 `a<sub>i</sub>` 和 `b<sub>i</sub>`（<strong>下标从 0 开始</strong>）的两个元素。注意，你可以按 <strong>任意</strong> 顺序 <strong>多次</strong> 交换一对特定下标指向的元素。

相同长度的两个数组 `source` 和 `target` 间的 <strong>汉明距离</strong> 是元素不同的下标数量。形式上，其值等于满足 `source[i] != target[i]` （<strong>下标从 0 开始</strong>）的下标 `i`（`0 <= i <= n-1`）的数量。

在对数组 `source` 执行 <strong>任意</strong> 数量的交换操作后，返回 `source` 和 `target` 间的 <strong>最小汉明距离</strong> 。

<strong>示例 1：</strong>

```
输入：source = [1,2,3,4], target = [2,1,4,5], allowedSwaps = [[0,1],[2,3]]
输出：1
解释：source 可以按下述方式转换：
- 交换下标 0 和 1 指向的元素：source = [2,1,3,4]
- 交换下标 2 和 3 指向的元素：source = [2,1,4,3]
source 和 target 间的汉明距离是 1 ，二者有 1 处元素不同，在下标 3 。
```

<strong>示例 2：</strong>

```
输入：source = [1,2,3,4], target = [1,3,2,4], allowedSwaps = []
输出：2
解释：不能对 source 执行交换操作。
source 和 target 间的汉明距离是 2 ，二者有 2 处元素不同，在下标 1 和下标 2 。
```

<strong>示例 3：</strong>

```
输入：source = [5,1,2,4,3], target = [1,5,4,2,3], allowedSwaps = [[0,4],[4,2],[1,3],[1,4]]
输出：0
```

<strong>提示：</strong>

- `n == source.length == target.length`

- `1 <= n <= 10⁵`

- `1 <= source[i], target[i] <= 10⁵`

- `0 <= allowedSwaps.length <= 10⁵`

- `allowedSwaps[i].length == 2`

- `0 <= a<sub>i</sub>, b<sub>i</sub><= n - 1`

- `a<sub>i</sub>!= b<sub>i</sub>`

## 二、思考过程

先抓住题目的对象与目标：**执行交换操作后的最小汉明距离**。它被标记为「深度优先搜索、并查集、数组」，难度为「中等」。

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
    def minimumHammingDistance(self, source, target, allowedSwaps):
        from collections import Counter
        n = len(source)
        parent = list(range(n))
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        for a, b in allowedSwaps:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb
        groups = {}
        for i in range(n):
            groups.setdefault(find(i), []).append(i)
        ans = 0
        for idxs in groups.values():
            c1 = Counter(source[i] for i in idxs)
            c2 = Counter(target[i] for i in idxs)
            ans += sum((c1 - c2).values())
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 7 行：`while parent[x] != x:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 10 行 `return x`；第 23 行 `return ans` |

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
    A["读题：执行交换操作后的最小汉明距离"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

