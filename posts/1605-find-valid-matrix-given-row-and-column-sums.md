---
title: "1605. 给定行和列的和求可行矩阵"
problem_id: "1605"
slug: "find-valid-matrix-given-row-and-column-sums"
difficulty: "中等"
category: "图论"
tags: ["贪心", "数组", "矩阵", "网络流"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-valid-matrix-given-row-and-column-sums/"
generated: "2026-12-04"
---

# 1605. 给定行和列的和求可行矩阵

> **难度**：中等　**主题**：贪心 · 数组 · 矩阵 · 网络流　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-valid-matrix-given-row-and-column-sums/)

## 一、题意与约束

给你两个非负整数数组 `rowSum` 和 `colSum` ，其中 `rowSum[i]` 是二维矩阵中第 `i` 行元素的和， `colSum[j]` 是第 `j` 列元素的和。换言之你不知道矩阵里的每个元素，但是你知道每一行和每一列的和。

请找到大小为 `rowSum.length x colSum.length` 的任意 <strong>非负整数</strong> 矩阵，且该矩阵满足 `rowSum` 和 `colSum` 的要求。

请你返回任意一个满足题目要求的二维矩阵，题目保证存在 <strong>至少一个</strong> 可行矩阵。

<strong>示例 1：</strong>

```
输入：rowSum = [3,8], colSum = [4,7]
输出：[[3,0],
 [1,7]]
解释：
第 0 行：3 + 0 = 3 == rowSum[0]
第 1 行：1 + 7 = 8 == rowSum[1]
第 0 列：3 + 1 = 4 == colSum[0]
第 1 列：0 + 7 = 7 == colSum[1]
行和列的和都满足题目要求，且所有矩阵元素都是非负的。
另一个可行的矩阵为：[[1,2],
 [3,5]]
```

<strong>示例 2：</strong>

```
输入：rowSum = [5,7,10], colSum = [8,6,8]
输出：[[0,5,0],
 [6,1,0],
 [2,0,8]]
```

<strong>示例 3：</strong>

```
输入：rowSum = [14,9], colSum = [6,9,8]
输出：[[0,9,5],
 [6,0,3]]
```

<strong>示例 4：</strong>

```
输入：rowSum = [1,0], colSum = [1]
输出：[[1],
 [0]]
```

<strong>示例 5：</strong>

```
输入：rowSum = [0], colSum = [0]
输出：[[0]]
```

<strong>提示：</strong>

- `1 <= rowSum.length, colSum.length <= 500`

- `0 <= rowSum[i], colSum[i] <= 10⁸`

- `sum(rowSum) == sum(colSum)`

## 二、思考过程

先抓住题目的对象与目标：**给定行和列的和求可行矩阵**。它被标记为「贪心、数组、矩阵、网络流」，难度为「中等」。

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
    def restoreMatrix(self, rowSum, colSum):
        m = len(rowSum)
        n = len(colSum)
        res = [[0] * n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                v = min(rowSum[i], colSum[j])
                res[i][j] = v
                rowSum[i] -= v
                colSum[j] -= v
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 5 行：`res = [[0] * n for _ in range(m)]` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 12 行 `return res` |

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
    A["读题：给定行和列的和求可行矩阵"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

