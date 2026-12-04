---
title: "3695. 交换元素后的最大交替和"
problem_id: "3695"
slug: "maximize-alternating-sum-using-swaps"
difficulty: "困难"
category: "图论"
tags: ["贪心", "并查集", "数组", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximize-alternating-sum-using-swaps/"
generated: "2026-12-04"
---

# 3695. 交换元素后的最大交替和

> **难度**：困难　**主题**：贪心 · 并查集 · 数组 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximize-alternating-sum-using-swaps/)

## 一、题意与约束

给你一个整数数组 `nums`。

你希望最大化 `nums` 的 <strong>交替和</strong>：将偶数下标的元素 <strong>相加</strong> 并 <strong>减去</strong> 奇数索引的元素获得的值。即 `nums[0] - nums[1] + nums[2] - nums[3]...`

同时给你一个二维整数数组 `swaps`，其中 `swaps[i] = [p<sub>i</sub>, q<sub>i</sub>]`。对于 `swaps` 中的每对 `[p<sub>i</sub>, q<sub>i</sub>]`，你可以交换索引 `p<sub>i</sub>` 和 `q<sub>i</sub>` 处的元素。这些交换可以进行任意次数和任意顺序。

返回 `nums` 可能的最大 <strong>交替和</strong>。

<strong>示例 1:</strong>

<strong>输入：</strong>nums = [1,2,3], swaps = [[0,2],[1,2]]

<strong>输出：</strong>4

<strong>解释：</strong>

当 `nums` 为 `[2, 1, 3]` 或 `[3, 1, 2]` 时，可以实现最大交替和。例如，你可以通过以下方式得到 `nums = [2, 1, 3]`。

- 交换 `nums[0]` 和 `nums[2]`。此时 `nums` 为 `[3, 2, 1]`。

- 交换 `nums[1]` 和 `nums[2]`。此时 `nums` 为 `[3, 1, 2]`。

- 交换 `nums[0]` 和 `nums[2]`。此时 `nums` 为 `[2, 1, 3]`。

<strong>示例 2:</strong>

<strong>输入：</strong>nums = [1,2,3], swaps = [[1,2]]

<strong>输出：</strong>2

<strong>解释：</strong>

不进行任何交换即可实现最大交替和。

<strong>示例 3:</strong>

<strong>输入：</strong>nums = [1,1000000000,1,1000000000,1,1000000000], swaps = []

<strong>输出：</strong>-2999999997

<strong>解释：</strong>

由于我们不能进行任何交换，因此不进行任何交换即可实现最大交替和。

<strong>提示:</strong>

- `2 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁹`

- `0 <= swaps.length <= 10⁵`

- `swaps[i] = [p<sub>i</sub>, q<sub>i</sub>]`

- `0 <= p<sub>i</sub>< q<sub>i</sub><= nums.length - 1`

- `[p<sub>i</sub>, q<sub>i</sub>] != [p<sub>j</sub>, q<sub>j</sub>]`

## 二、思考过程

先抓住题目的对象与目标：**交换元素后的最大交替和**。它被标记为「贪心、并查集、数组、排序」，难度为「困难」。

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
    def maxAlternatingSum(self, nums: List[int], swaps: List[List[int]]) -> int:
        n = len(nums)
        parent = list(range(n))
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        for p, q in swaps:
            rp, rq = find(p), find(q)
            if rp != rq:
                parent[rp] = rq
        comp = {}
        for i in range(n):
            comp.setdefault(find(i), []).append(i)
        ans = 0
        for root, idxs in comp.items():
            plus = sum(1 for i in idxs if i % 2 == 0)
            vals = sorted((nums[i] for i in idxs), reverse=True)
            ans += sum(vals[:plus]) - sum(vals[plus:])
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 7 行：`while parent[x] != x:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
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
    A["读题：交换元素后的最大交替和"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

