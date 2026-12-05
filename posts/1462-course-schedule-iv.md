---
title: "1462. 课程表 IV"
problem_id: "1462"
slug: "course-schedule-iv"
difficulty: "中等"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "图", "拓扑排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/course-schedule-iv/"
generated: "2026-12-05"
---

# 1462. 课程表 IV

> **难度**：中等　**主题**：深度优先搜索 · 广度优先搜索 · 图 · 拓扑排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/course-schedule-iv/)

## 一、题意与约束

你总共需要上 `numCourses` 门课，课程编号依次为 `0` 到 `numCourses-1` 。你会得到一个数组 `prerequisite` ，其中 `prerequisites[i] = [a<sub>i</sub>, b<sub>i</sub>]` 表示如果你想选 `b<sub>i</sub>` 课程，你<strong>必须</strong> 先选 `a<sub>i</sub>` 课程。

- 有的课会有直接的先修课程，比如如果想上课程 `1` ，你必须先上课程 `0` ，那么会以 `[0,1]` 数对的形式给出先修课程数对。

先决条件也可以是 <strong>间接</strong> 的。如果课程 `a` 是课程 `b` 的先决条件，课程 `b` 是课程 `c` 的先决条件，那么课程 `a` 就是课程 `c` 的先决条件。

你也得到一个数组 `queries` ，其中 `queries[j] = [u<sub>j</sub>, v<sub>j</sub>]`。对于第 `j` 个查询，您应该回答课程 `u<sub>j</sub>` 是否是课程 `v<sub>j</sub>` 的先决条件。

返回一个布尔数组 `answer` ，其中 `answer[j]` 是第 `j` 个查询的答案。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/05/01/courses4-1-graph.jpg)

```
输入：numCourses = 2, prerequisites = [[1,0]], queries = [[0,1],[1,0]]
输出：[false,true]
解释：[1, 0] 数对表示在你上课程 0 之前必须先上课程 1。
课程 0 不是课程 1 的先修课程，但课程 1 是课程 0 的先修课程。
```

<strong>示例 2：</strong>

```
输入：numCourses = 2, prerequisites = [], queries = [[1,0],[0,1]]
输出：[false,false]
解释：没有先修课程对，所以每门课程之间是独立的。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/05/01/courses4-3-graph.jpg)

```
输入：numCourses = 3, prerequisites = [[1,2],[1,0],[2,0]], queries = [[1,0],[1,2]]
输出：[true,true]
```

<strong>提示：</strong>

- `2 <= numCourses <= 100`

- `0 <= prerequisites.length <= (numCourses * (numCourses - 1) / 2)`

- `prerequisites[i].length == 2`

- `0 <= a<sub>i</sub>, b<sub>i</sub><= numCourses - 1`

- `a<sub>i</sub>!= b<sub>i</sub>`

- 每一对 `[a<sub>i</sub>, b<sub>i</sub>]` 都 <strong>不同</strong>

- 先修课程图中没有环。

- `1 <= queries.length <= 10⁴`

- `0 <= u<sub>i</sub>, v<sub>i</sub><= numCourses - 1`

- `u<sub>i</sub>!= v<sub>i</sub>`

## 二、思考过程

先抓住题目的对象与目标：**课程表 IV**。它被标记为「深度优先搜索、广度优先搜索、图、拓扑排序」，难度为「中等」。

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
    def checkIfPrerequisite(self, numCourses, prerequisites, queries):
        n = numCourses
        reach = [[False] * n for _ in range(n)]
        for a, b in prerequisites:
            reach[a][b] = True
        for k in range(n):
            for i in range(n):
                if reach[i][k]:
                    rowk = reach[k]
                    rowi = reach[i]
                    for j in range(n):
                        if rowk[j]:
                            rowi[j] = True
        return [reach[a][b] for a, b in queries]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 4 行：`reach = [[False] * n for _ in range(n)]` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 15 行 `return [reach[a][b] for a, b in queries]` |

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
    A["读题：课程表 IV"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

