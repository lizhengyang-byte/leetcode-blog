---
title: "399. 除法求值"
problem_id: "399"
slug: "evaluate-division"
difficulty: "中等"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "并查集", "图", "数组", "字符串", "最短路", "Floyd 算法", "Bellman–Ford 算法"]
language: "Python 3"
source: "https://leetcode.cn/problems/evaluate-division/"
generated: "2026-12-04"
---

# 399. 除法求值

> **难度**：中等　**主题**：深度优先搜索 · 广度优先搜索 · 并查集 · 图 · 数组 · 字符串 · 最短路 · Floyd 算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/evaluate-division/)

## 一、题意与约束

给你一个变量对数组 `equations` 和一个实数值数组 `values` 作为已知条件，其中 `equations[i] = [A<sub>i</sub>, B<sub>i</sub>]` 和 `values[i]` 共同表示等式 `A<sub>i</sub>/ B<sub>i</sub>= values[i]` 。每个 `A<sub>i</sub>` 或 `B<sub>i</sub>` 是一个表示单个变量的字符串。

另有一些以数组 `queries` 表示的问题，其中 `queries[j] = [C<sub>j</sub>, D<sub>j</sub>]` 表示第 `j` 个问题，请你根据已知条件找出 `C<sub>j</sub>/ D<sub>j</sub>= ?` 的结果作为答案。

返回 <strong>所有问题的答案</strong> 。如果存在某个无法确定的答案，则用 `-1.0` 替代这个答案。如果问题中出现了给定的已知条件中没有出现的字符串，也需要用 `-1.0` 替代这个答案。

<strong>注意：</strong>输入总是有效的。你可以假设除法运算中不会出现除数为 0 的情况，且不存在任何矛盾的结果。

<strong>注意：</strong>未在等式列表中出现的变量是未定义的，因此无法确定它们的答案。

<strong>示例 1：</strong>

```
输入：equations = [["a","b"],["b","c"]], values = [2.0,3.0], queries = [["a","c"],["b","a"],["a","e"],["a","a"],["x","x"]]
输出：[6.00000,0.50000,-1.00000,1.00000,-1.00000]
解释：
条件：a / b = 2.0, b / c = 3.0
问题：a / c = ?, b / a = ?, a / e = ?, a / a = ?, x / x = ?
结果：[6.0, 0.5, -1.0, 1.0, -1.0 ]
注意：x 是未定义的 => -1.0
```

<strong>示例 2：</strong>

```
输入：equations = [["a","b"],["b","c"],["bc","cd"]], values = [1.5,2.5,5.0], queries = [["a","c"],["c","b"],["bc","cd"],["cd","bc"]]
输出：[3.75000,0.40000,5.00000,0.20000]
```

<strong>示例 3：</strong>

```
输入：equations = [["a","b"]], values = [0.5], queries = [["a","b"],["b","a"],["a","c"],["x","y"]]
输出：[0.50000,2.00000,-1.00000,-1.00000]
```

<strong>提示：</strong>

- `1 <= equations.length <= 20`

- `equations[i].length == 2`

- `1 <= A<sub>i</sub>.length, B<sub>i</sub>.length <= 5`

- `values.length == equations.length`

- `0.0 < values[i] <= 20.0`

- `1 <= queries.length <= 20`

- `queries[i].length == 2`

- `1 <= C<sub>j</sub>.length, D<sub>j</sub>.length <= 5`

- `A<sub>i</sub>, B<sub>i</sub>, C<sub>j</sub>, D<sub>j</sub>` 由小写英文字母与数字组成

## 二、思考过程

先抓住题目的对象与目标：**除法求值**。它被标记为「深度优先搜索、广度优先搜索、并查集、图」，难度为「中等」。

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
from typing import List, Optional
class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        graph = {}
        for (a, b), v in zip(equations, values):
            graph.setdefault(a, {})[b] = v
            graph.setdefault(b, {})[a] = 1.0 / v
        def bfs(src, dst):
            if src not in graph or dst not in graph:
                return -1.0
            stack = [(src, 1.0)]
            seen = {src}
            while stack:
                node, val = stack.pop()
                if node == dst:
                    return val
                for nb, w in graph[node].items():
                    if nb not in seen:
                        seen.add(nb)
                        stack.append((nb, val * w))
            return -1.0
        return [bfs(a, b) for a, b in queries]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 5 行：`for (a, b), v in zip(equations, values):` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；搜索函数展开状态空间；栈保存待处理状态 |
| 返回 | 第 10 行 `return -1.0`；第 16 行 `return val` |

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
    A["读题：除法求值"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

