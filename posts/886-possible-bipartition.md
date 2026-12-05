---
title: "886. 可能的二分法"
problem_id: "886"
slug: "possible-bipartition"
difficulty: "中等"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "并查集", "图", "图的着色", "二分图"]
language: "Python 3"
source: "https://leetcode.cn/problems/possible-bipartition/"
generated: "2026-12-05"
---

# 886. 可能的二分法

> **难度**：中等　**主题**：深度优先搜索 · 广度优先搜索 · 并查集 · 图 · 图的着色 · 二分图　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/possible-bipartition/)

## 一、题意与约束

给定一组 `n` 人（编号为 `1, 2, ..., n`）， 我们想把每个人分进<strong>任意</strong>大小的两组。每个人都可能不喜欢其他人，那么他们不应该属于同一组。

给定整数 `n` 和数组 `dislikes` ，其中 `dislikes[i] = [a<sub>i</sub>, b<sub>i</sub>]` ，表示不允许将编号为 `a<sub>i</sub>` 和 `b<sub>i</sub>`的人归入同一组。当可以用这种方法将所有人分进两组时，返回 `true`；否则返回 `false`。

<strong>示例 1：</strong>

```
输入：n = 4, dislikes = [[1,2],[1,3],[2,4]]
输出：true
解释：group1 [1,4], group2 [2,3]
```

<strong>示例 2：</strong>

```
输入：n = 3, dislikes = [[1,2],[1,3],[2,3]]
输出：false
```

<strong>示例 3：</strong>

```
输入：n = 5, dislikes = [[1,2],[2,3],[3,4],[4,5],[1,5]]
输出：false
```

<strong>提示：</strong>

- `1 <= n <= 2000`

- `0 <= dislikes.length <= 10⁴`

- `dislikes[i].length == 2`

- `1 <= dislikes[i][j] <= n`

- `a<sub>i</sub>< b<sub>i</sub>`

- `dislikes` 中每一组都 <strong>不同</strong>

## 二、思考过程

先抓住题目的对象与目标：**可能的二分法**。它被标记为「深度优先搜索、广度优先搜索、并查集、图」，难度为「中等」。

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
    def possibleBipartition(self, N, dislikes):
        g = [[] for _ in range(N + 1)]
        for a, b in dislikes:
            g[a].append(b); g[b].append(a)
        color = [-1] * (N + 1)
        for i in range(1, N + 1):
            if color[i] == -1:
                color[i] = 0; st = [i]
                while st:
                    u = st.pop()
                    for v in g[u]:
                        if color[v] == -1:
                            color[v] = 1 - color[u]; st.append(v)
                        elif color[v] == color[u]:
                            return False
        return True

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 3 行：`g = [[] for _ in range(N + 1)]` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 16 行 `return False`；第 17 行 `return True` |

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
    A["读题：可能的二分法"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

