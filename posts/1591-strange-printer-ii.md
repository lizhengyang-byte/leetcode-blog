---
title: "1591. 奇怪的打印机 II"
problem_id: "1591"
slug: "strange-printer-ii"
difficulty: "困难"
category: "图论"
tags: ["图", "拓扑排序", "数组", "有向无环图", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/strange-printer-ii/"
generated: "2026-12-05"
---

# 1591. 奇怪的打印机 II

> **难度**：困难　**主题**：图 · 拓扑排序 · 数组 · 有向无环图 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/strange-printer-ii/)

## 一、题意与约束

给你一个奇怪的打印机，它有如下两个特殊的打印规则：

- 每一次操作时，打印机会用同一种颜色打印一个矩形的形状，每次打印会覆盖矩形对应格子里原本的颜色。

- 一旦矩形根据上面的规则使用了一种颜色，那么 <strong>相同的颜色不能再被使用</strong>。

给你一个初始没有颜色的 `m x n` 的矩形 `targetGrid` ，其中 `targetGrid[row][col]` 是位置 `(row, col)` 的颜色。

如果你能按照上述规则打印出矩形<em></em>`targetGrid` ，请你返回 `true` ，否则返回 `false` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/09/19/sample_1_1929.png)

```
输入：targetGrid = [[1,1,1,1],[1,2,2,1],[1,2,2,1],[1,1,1,1]]
输出：true
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/09/19/sample_2_1929.png)

```
输入：targetGrid = [[1,1,1,1],[1,1,3,3],[1,1,3,4],[5,5,1,4]]
输出：true
```

<strong>示例 3：</strong>

```
输入：targetGrid = [[1,2,1],[2,1,2],[1,2,1]]
输出：false
解释：没有办法得到 targetGrid ，因为每一轮操作使用的颜色互不相同。
```

<strong>示例 4：</strong>

```
输入：targetGrid = [[1,1,1],[3,1,3]]
输出：false
```

<strong>提示：</strong>

- `m == targetGrid.length`

- `n == targetGrid[i].length`

- `1 <= m, n <= 60`

- `1 <= targetGrid[row][col] <= 60`

## 二、思考过程

先抓住题目的对象与目标：**奇怪的打印机 II**。它被标记为「图、拓扑排序、数组、有向无环图」，难度为「困难」。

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
    def isPrintable(self, targetGrid):
        m = len(targetGrid)
        n = len(targetGrid[0])
        bounds = {}
        for i in range(m):
            for j in range(n):
                c = targetGrid[i][j]
                if c in bounds:
                    r1, r2, c1, c2 = bounds[c]
                    bounds[c] = (min(r1, i), max(r2, i), min(c1, j), max(c2, j))
                else:
                    bounds[c] = (i, i, j, j)
        graph = {c: set() for c in bounds}
        indeg = {c: 0 for c in bounds}
        for c, (r1, r2, c1, c2) in bounds.items():
            for i in range(r1, r2 + 1):
                for j in range(c1, c2 + 1):
                    o = targetGrid[i][j]
                    if o != c and o not in graph[c]:
                        graph[c].add(o)
                        indeg[o] += 1
        stack = [c for c in indeg if indeg[c] == 0]
        cnt = 0
        while stack:
            c = stack.pop()
            cnt += 1
            for o in graph[c]:
                indeg[o] -= 1
                if indeg[o] == 0:
                    stack.append(o)
        return cnt == len(bounds)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 10 处循环；首个循环在第 6 行：`for i in range(m):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；栈保存待处理状态 |
| 返回 | 第 32 行 `return cnt == len(bounds)` |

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
    A["读题：奇怪的打印机 II"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

