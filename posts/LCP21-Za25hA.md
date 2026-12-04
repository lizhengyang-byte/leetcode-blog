---
title: "LCP 21. 追逐游戏"
problem_id: "LCP 21"
slug: "Za25hA"
difficulty: "困难"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "图", "拓扑排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/Za25hA/"
generated: "2026-12-04"
---

# LCP 21. 追逐游戏

> **难度**：困难　**主题**：深度优先搜索 · 广度优先搜索 · 图 · 拓扑排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/Za25hA/)

## 一、题意与约束

秋游中的小力和小扣设计了一个追逐游戏。他们选了秋日市集景区中的 N 个景点，景点编号为 1~N。此外，他们还选择了 N 条小路，满足任意两个景点之间都可以通过小路互相到达，且不存在两条连接景点相同的小路。整个游戏场景可视作一个无向连通图，记作二维数组 `edges`，数组中以 `[a,b]` 形式表示景点 a 与景点 b 之间有一条小路连通。

小力和小扣只能沿景点间的小路移动。小力的目标是在最快时间内追到小扣，小扣的目标是尽可能延后被小力追到的时间。游戏开始前，两人分别站在两个不同的景点 `startA` 和 `startB`。每一回合，小力先行动，小扣观察到小力的行动后再行动。小力和小扣在每回合可选择以下行动之一：
- 移动至相邻景点
- 留在原地

如果小力追到小扣（即两人于某一时刻出现在同一位置），则游戏结束。若小力可以追到小扣，请返回最少需要多少回合；若小力无法追到小扣，请返回 -1。

注意：小力和小扣一定会采取最优移动策略。

**示例 1：**
>输入：`edges = [[1,2],[2,3],[3,4],[4,1],[2,5],[5,6]], startA = 3, startB = 5`
>
>输出：`3`
>
>解释：
>![image.png](https://pic.leetcode.cn/1597991318-goeHHr-image.png){:height="250px"}
>
>第一回合，小力移动至 2 号点，小扣观察到小力的行动后移动至 6 号点；
>第二回合，小力移动至 5 号点，小扣无法移动，留在原地；
>第三回合，小力移动至 6 号点，小力追到小扣。返回 3。


**示例 2：**
>输入：`edges = [[1,2],[2,3],[3,4],[4,1]], startA = 1, startB = 3`
>
>输出：`-1`
>
>解释：
>![image.png](https://pic.leetcode.cn/1597991157-QfeakF-image.png){:height="250px"}
>
>小力如果不动，则小扣也不动；否则小扣移动到小力的对角线位置。这样小力无法追到小扣。

**提示：**
- `edges` 的长度等于图中节点个数
- `3 <= edges.length <= 10^5`
- `1 <= edges[i][0], edges[i][1] <= edges.length 且 edges[i][0] != edges[i][1]`
- `1 <= startA, startB <= edges.length 且 startA != startB`

## 二、思考过程

先抓住题目的对象与目标：**追逐游戏**。它被标记为「深度优先搜索、广度优先搜索、图、拓扑排序」，难度为「困难」。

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
from collections import deque
class Solution:
    def chaseGame(self, edges: list[list[int]], startA: int, startB: int) -> int:
        n=len(edges)
        g=[[] for _ in range(n+1)]
        deg=[0]*(n+1)
        for a,b in edges:
            g[a].append(b);g[b].append(a);deg[a]+=1;deg[b]+=1
        if startB in g[startA]: return 1
        q=deque(i for i in range(1,n+1) if deg[i]==1)
        alive=[True]*(n+1)
        while q:
            u=q.popleft();alive[u]=False
            for v in g[u]:
                if alive[v]:
                    deg[v]-=1
                    if deg[v]==1:q.append(v)
        cyc=[i for i in range(1,n+1) if alive[i]]
        cs=set(cyc)
        if startB in cs and len(cyc)>3: return -1
        def bfs(s):
            d=[-1]*(n+1);d[s]=0;qq=deque([s])
            while qq:
                u=qq.popleft()
                for v in g[u]:
                    if d[v]<0:d[v]=d[u]+1;qq.append(v)
            return d
        da=bfs(startA);db=bfs(startB)
        entry=min(cyc,key=lambda x:db[x])
        if len(cyc)>3 and da[entry]>db[entry]+1:return -1
        ans=0
        for i in range(1,n+1):
            if da[i]>db[i]+1 and da[i]>ans:ans=da[i]
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 9 处循环；首个循环在第 5 行：`g=[[] for _ in range(n+1)]` |
| 分支 | 9 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；队列控制搜索顺序；搜索函数展开状态空间 |
| 返回 | 第 9 行 `if startB in g[startA]: return 1`；第 20 行 `if startB in cs and len(cyc)>3: return -1` |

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
    A["读题：追逐游戏"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

