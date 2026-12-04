---
title: "1627. 带阈值的图连通性"
problem_id: "1627"
slug: "graph-connectivity-with-threshold"
difficulty: "困难"
category: "图论"
tags: ["并查集", "数组", "数学", "数论"]
language: "Python 3"
source: "https://leetcode.cn/problems/graph-connectivity-with-threshold/"
generated: "2026-12-04"
---

# 1627. 带阈值的图连通性

> **难度**：困难　**主题**：并查集 · 数组 · 数学 · 数论　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/graph-connectivity-with-threshold/)

## 一、题意与约束

有 `n` 座城市，编号从 `1` 到 `n` 。编号为 `x` 和 `y` 的两座城市直接连通的前提是： `x` 和 `y` 的公因数中，至少有一个 <strong>严格大于</strong> 某个阈值 `threshold` 。更正式地说，如果存在整数 `z` ，且满足以下所有条件，则编号 `x` 和 `y` 的城市之间有一条道路：

- `x % z == 0`

- `y % z == 0`

- `z > threshold`

给你两个整数 `n` 和 `threshold` ，以及一个待查询数组，请你判断每个查询`queries[i] = [a<sub>i</sub>, b<sub>i</sub>]` 指向的城市 `a<sub>i</sub>` 和 `b<sub>i</sub>` 是否连通（即，它们之间是否存在一条路径）。

返回数组 `answer` ，其中`answer.length == queries.length` 。如果第 `i` 个查询中指向的城市 `a<sub>i</sub>` 和 `b<sub>i</sub>` 连通，则 `answer[i]` 为 `true` ；如果不连通，则 `answer[i]` 为 `false` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/10/18/ex1.jpg)

```
输入：n = 6, threshold = 2, queries = [[1,4],[2,5],[3,6]]
输出：[false,false,true]
解释：每个数的因数如下：
1: 1
2: 1, 2
3: 1, 3
4: 1, 2, 4
5: 1, 5
6: 1, 2, 3, 6
所有大于阈值的的因数已经加粗标识，只有城市 3 和 6 共享公约数 3 ，因此结果是： 
[1,4] 1 与 4 不连通
[2,5] 2 与 5 不连通
[3,6] 3 与 6 连通，存在路径 3--6
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/10/18/tmp.jpg)

```
输入：n = 6, threshold = 0, queries = [[4,5],[3,4],[3,2],[2,6],[1,3]]
输出：[true,true,true,true,true]
解释：每个数的因数与上一个例子相同。但是，由于阈值为 0 ，所有的因数都大于阈值。因为所有的数字共享公因数 1 ，所以所有的城市都互相连通。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/10/16/ex3.jpg)

```
输入：n = 5, threshold = 1, queries = [[4,5],[4,5],[3,2],[2,3],[3,4]]
输出：[false,false,false,false,false]
解释：只有城市 2 和 4 共享的公约数 2 严格大于阈值 1 ，所以只有这两座城市是连通的。
注意，同一对节点 [x, y] 可以有多个查询，并且查询 [x，y] 等同于查询 [y，x] 。
```

<strong>提示：</strong>

- `2 <= n <= 10⁴`

- `0 <= threshold <= n`

- `1 <= queries.length <= 10⁵`

- `queries[i].length == 2`

- `1 <= a<sub>i</sub>, b<sub>i</sub><= cities`

- `a<sub>i</sub>!= b<sub>i</sub>`

## 二、思考过程

先抓住题目的对象与目标：**带阈值的图连通性**。它被标记为「并查集、数组、数学、数论」，难度为「困难」。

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
    def areConnected(self, n, threshold, queries):
        par = list(range(n + 1))
        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x
        for z in range(threshold + 1, n + 1):
            for m in range(z + z, n + 1, z):
                ra, rb = find(z), find(m)
                if ra != rb:
                    par[ra] = rb
        res = []
        for a, b in queries:
            res.append(find(a) == find(b))
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 5 行：`while par[x] != x:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 8 行 `return x`；第 17 行 `return res` |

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
    A["读题：带阈值的图连通性"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

