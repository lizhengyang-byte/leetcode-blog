---
title: "3547. 图中边值的最大和"
problem_id: "3547"
slug: "maximum-sum-of-edge-values-in-a-graph"
difficulty: "困难"
category: "图论"
tags: ["贪心", "图", "数学"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-sum-of-edge-values-in-a-graph/"
generated: "2026-12-04"
---

# 3547. 图中边值的最大和

> **难度**：困难　**主题**：贪心 · 图 · 数学　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-sum-of-edge-values-in-a-graph/)

## 一、题意与约束

给你一个包含 `n` 个节点的 <strong>无向连通图</strong>，节点按从 `0` 到 `n - 1` 编号。每个节点 <strong>最多</strong>与其他两个节点相连。

图中包含 `m` 条边，使用一个二维数组 `edges` 表示，其中 `edges[i] = [a<sub>i</sub>, b<sub>i</sub>]` 表示节点 `a<sub>i</sub>` 和节点 `b<sub>i</sub>` 之间有一条边。

你需要为每个节点分配一个从 `1` 到 `n` 的 <strong>唯一</strong>值。边的值定义为其两端节点值的 <strong>乘积</strong>。

你的得分是图中所有边值的总和。

返回你可以获得的 <strong>最大</strong>得分。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/05/12/screenshot-from-2025-05-13-01-27-52.png)

<strong>输入：</strong>n = 4, edges = [[0,1],[1,2],[2,3]]

<strong>输出：</strong>23

<strong>解释：</strong>

上图展示了一个最优的节点值分配方式。边值的总和为：`(1 * 3) + (3 * 4) + (4 * 2) = 23`。

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/03/23/graphproblemex2drawio.png)

<strong>输入：</strong> n = 6, edges = [[0,3],[4,5],[2,0],[1,3],[2,4],[1,5]]

<strong>输出：</strong> 82

<strong>解释：</strong>

上图展示了一个最优的节点值分配方式。边值的总和为：`(1 * 2) + (2 * 4) + (4 * 6) + (6 * 5) + (5 * 3) + (3 * 1) = 82`。

<strong>提示：</strong>

- `1 <= n <= 5 * 10⁴`

- `m == edges.length`

- `1 <= m <= n`

- `edges[i].length == 2`

- `0 <= a<sub>i</sub>, b<sub>i</sub>< n`

- `a<sub>i</sub>!= b<sub>i</sub>`

- 图中不存在重复边。

- 图是连通的。

- 每个节点最多与其他两个节点相连。

## 二、思考过程

先抓住题目的对象与目标：**图中边值的最大和**。它被标记为「贪心、图、数学」，难度为「困难」。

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
    def maxScore(self, n: int, edges: List[List[int]]) -> int:
        seq=[]
        x=1
        while x<=n:
            seq.append(x);x+=2
        x=n if n%2==0 else n-1
        while x>=2:
            seq.append(x);x-=2
        ans=sum(seq[i]*seq[i+1] for i in range(n-1))
        if len(edges)==n:
            ans+=seq[-1]*seq[0]
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 6 行：`while x<=n:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 14 行 `return ans` |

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
    A["读题：图中边值的最大和"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

