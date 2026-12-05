---
title: "3017. 按距离统计房屋对数目 II"
problem_id: "3017"
slug: "count-the-number-of-houses-at-a-certain-distance-ii"
difficulty: "困难"
category: "图论"
tags: ["图", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-the-number-of-houses-at-a-certain-distance-ii/"
generated: "2026-12-05"
---

# 3017. 按距离统计房屋对数目 II

> **难度**：困难　**主题**：图 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-the-number-of-houses-at-a-certain-distance-ii/)

## 一、题意与约束

给你三个<strong>正整数</strong>`n` 、`x` 和 `y` 。

在城市中，存在编号从 `1` 到 `n` 的房屋，由 `n` 条街道相连。对所有 `1 <= i < n` ，都存在一条街道连接编号为 `i` 的房屋与编号为 `i + 1` 的房屋。另存在一条街道连接编号为 `x` 的房屋与编号为 `y` 的房屋。

对于每个 `k`（`1 <= k <= n`），你需要找出所有满足要求的 <strong>房屋对</strong>`[house<sub>1</sub>, house<sub>2</sub>]` ，即从 `house<sub>1</sub>` 到 `house<sub>2</sub>` 需要经过的<strong>最少</strong> 街道数为 `k` 。

返回一个下标从 <strong>1</strong> 开始且长度为 `n` 的数组 `result` ，其中 `result[k]` 表示所有满足要求的房屋对的数量，即从一个房屋到另一个房屋需要经过的<strong>最少</strong>街道数为 `k` 。

<strong>注意</strong>，`x` 与 `y` 可以 <strong>相等</strong>。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/12/20/example2.png)

```
输入：n = 3, x = 1, y = 3
输出：[6,0,0]
解释：让我们检视每个房屋对
- 对于房屋对 (1, 2)，可以直接从房屋 1 到房屋 2。
- 对于房屋对 (2, 1)，可以直接从房屋 2 到房屋 1。
- 对于房屋对 (1, 3)，可以直接从房屋 1 到房屋 3。
- 对于房屋对 (3, 1)，可以直接从房屋 3 到房屋 1。
- 对于房屋对 (2, 3)，可以直接从房屋 2 到房屋 3。
- 对于房屋对 (3, 2)，可以直接从房屋 3 到房屋 2。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/12/20/example3.png)

```
输入：n = 5, x = 2, y = 4
输出：[10,8,2,0,0]
解释：对于每个距离 k ，满足要求的房屋对如下：
- 对于 k == 1，满足要求的房屋对有 (1, 2), (2, 1), (2, 3), (3, 2), (2, 4), (4, 2), (3, 4), (4, 3), (4, 5), 以及 (5, 4)。
- 对于 k == 2，满足要求的房屋对有 (1, 3), (3, 1), (1, 4), (4, 1), (2, 5), (5, 2), (3, 5), 以及 (5, 3)。
- 对于 k == 3，满足要求的房屋对有 (1, 5)，以及 (5, 1) 。
- 对于 k == 4 和 k == 5，不存在满足要求的房屋对。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/12/20/example5.png)

```
输入：n = 4, x = 1, y = 1
输出：[6,4,2,0]
解释：对于每个距离 k ，满足要求的房屋对如下：
- 对于 k == 1，满足要求的房屋对有 (1, 2), (2, 1), (2, 3), (3, 2), (3, 4), 以及 (4, 3)。
- 对于 k == 2，满足要求的房屋对有 (1, 3), (3, 1), (2, 4), 以及 (4, 2)。
- 对于 k == 3，满足要求的房屋对有 (1, 4), 以及 (4, 1)。
- 对于 k == 4，不存在满足要求的房屋对。
```

<strong>提示：</strong>

- `2 <= n <= 10⁵`

- `1 <= x, y <= n`

## 二、思考过程

先抓住题目的对象与目标：**按距离统计房屋对数目 II**。它被标记为「图、前缀和」，难度为「困难」。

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
    def countOfPairs(self, n: int, x: int, y: int) -> list[int]:
        if x>y: x,y=y,x
        ring=y-x+1; left=x-1; right=n-y
        ans=[0]*n
        def add(arr):
            for i,v in enumerate(arr): ans[i]+=v
        def both_ring(rl):
            b=[0]*n
            for k in range(1,(rl-1)//2+1): b[k-1]+=rl
            if rl%2==0: b[rl//2-1]+=rl//2
            return b
        def same_line(ll):
            b=[0]*n
            for k in range(1,ll+1): b[k-1]+=ll-k
            return b
        def line_ring(ll,rl):
            b=[0]*n
            for k in range(1,ll+rl+1):
                mx=min(k-1,rl//2); mn=max(0,k-ll)
                if mn<=mx:
                    b[k-1]+=(mx-mn+1)*2
                    if mn==0: b[k-1]-=1
                    if mx*2==rl: b[k-1]-=1
            return b
        def line_line(ll,rr):
            b=[0]*n
            for k in range(1,ll+rr+3):
                mx=min(ll,k-1-(x<y)); mn=max(1,k-rr-(x<y))
                if mn<=mx: b[k-1]+=mx-mn+1
            return b
        add(both_ring(ring));add(same_line(left));add(same_line(right))
        add(line_ring(left,ring));add(line_ring(right,ring));add(line_line(left,right))
        return [v*2 for v in ans]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 7 行：`for i,v in enumerate(arr): ans[i]+=v` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 12 行 `return b`；第 16 行 `return b` |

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
    A["读题：按距离统计房屋对数目 II"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。


## 十二、深读：从会写到写对

这道题适合作为 **图论** 的迁移训练。深读要区分“图的表示”与“图的算法”。邻接表省空间、邻接矩阵省判断；BFS 的正确性来自队列的层序性，Dijkstra 的正确性来自非负边权下的贪心选择。把松弛写成三角不等式，就能看清为什么负权会让贪心失效。

把当前解法拆成三层：

1. **表示层**：输入被压缩成什么状态？状态必须足够小，且能区分不同答案。
2. **转移层**：每一步只改变常数个状态；若一次改变太多，说明状态定义还不够抽象。
3. **证明层**：用「初始成立 → 转移保持 → 终止给出答案」三段式检查，而不是只靠样例。

进一步追问：如果数据规模扩大十倍，当前最昂贵的操作是什么？能否用预处理、单调性、空间换时间或在线维护把它压掉？把答案写进代码注释，下一篇同类题就能直接复用这套骨架。
