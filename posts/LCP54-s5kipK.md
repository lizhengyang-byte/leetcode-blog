---
title: "LCP 54. 夺回据点"
problem_id: "LCP 54"
slug: "s5kipK"
difficulty: "困难"
category: "图论"
tags: ["图", "数组", "双连通分量"]
language: "Python 3"
source: "https://leetcode.cn/problems/s5kipK/"
generated: "2026-12-04"
---

# LCP 54. 夺回据点

> **难度**：困难　**主题**：图 · 数组 · 双连通分量　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/s5kipK/)

## 一、题意与约束

欢迎各位勇者来到力扣城，本次试炼主题为「夺回据点」。

魔物了占领若干据点，这些据点被若干条道路相连接，`roads[i] = [x, y]` 表示编号 `x`、`y` 的两个据点通过一条道路连接。

现在勇者要将按照以下原则将这些据点逐一夺回：

- 在开始的时候，勇者可以花费资源先夺回一些据点，初始夺回第 `j` 个据点所需消耗的资源数量为 `cost[j]` 

- 接下来，勇者在不消耗资源情况下，每次可以夺回**一个**和「已夺回据点」相连接的魔物据点，并对其进行夺回

> 注：为了防止魔物暴动，勇者在每一次夺回据点后（包括花费资源夺回据点后），需要保证剩余的所有魔物据点之间是相连通的（不经过「已夺回据点」）。

请返回勇者夺回所有据点需要消耗的最少资源数量。

**注意：**
- 输入保证初始所有据点都是连通的，且不存在重边和自环

**示例 1：**
>输入：
>`cost = [1,2,3,4,5,6]`
>`roads = [[0,1],[0,2],[1,3],[2,3],[1,2],[2,4],[2,5]]`
>
>输出：`6`
>
>解释：
>勇者消耗资源 `6` 夺回据点 `0` 和 `4`，魔物据点 `1、2、3、5` 相连通；
>第一次夺回据点 `1`，魔物据点 `2、3、5` 相连通；
>第二次夺回据点 `3`，魔物据点 `2、5` 相连通；
>第三次夺回据点 `2`，剩余魔物据点 `5`；
>第四次夺回据点 `5`，无剩余魔物据点；
>因此最少需要消耗资源为 `6`，可占领所有据点。
![image.png](https://pic.leetcode.cn/1648706944-KJstUN-image.png){:height=170px}

**示例 2：**
>输入：
>`cost = [3,2,1,4]`
>`roads = [[0,2],[2,3],[3,1]]`
>
>输出：`2`
>
>解释：
>勇者消耗资源 `2` 夺回据点 `1`，魔物据点 `0、2、3` 相连通；
>第一次夺回据点 `3`，魔物据点 `2、0` 相连通；
>第二次夺回据点 `2`，剩余魔物据点 `0`；
>第三次夺回据点 `0`，无剩余魔物据点；
>因此最少需要消耗资源为 `2`，可占领所有据点。
![image.png](https://pic.leetcode.cn/1648707186-LJRwzU-image.png){:height=60px}

**提示：**
- `1 <= roads.length, cost.length <= 10^5`
- `0 <= roads[i][0], roads[i][1] < cost.length`
- `1 <= cost[i] <= 10^9`

## 二、思考过程

先抓住题目的对象与目标：**夺回据点**。它被标记为「图、数组、双连通分量」，难度为「困难」。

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
import sys
sys.setrecursionlimit(300000)
class Solution:
    def minimumCost(self, cost: List[int], roads: List[List[int]]) -> int:
        n=len(cost)
        if n==1:return cost[0]
        G=[[] for _ in range(n)]
        for i,j in roads:
            G[i].append(j);G[j].append(i)
        low=[n]*n;seen={};cut=[0]*n;root=0
        def tarjan(i):
            seen[i]=len(seen)
            children=0
            for j in G[i]:
                if j in seen:
                    low[i]=min(low[i],seen[j]);continue
                children+=1;tarjan(j)
                low[i]=min(low[i],low[j])
                if seen[i]<=low[j]:cut[i]+= (i!=root or children>1)
        tarjan(root)
        done=[0]*n;res=[]
        def dfs2(i):
            done[i]=1;mc=cost[i];cv=set()
            for j in G[i]:
                if done[j]:continue
                if cut[j]:cv.add(j);continue
                a,b=dfs2(j);mc=min(mc,a);cv|=b
            return mc,cv
        for i in range(n):
            if done[i] or cut[i]:continue
            mc,cv=dfs2(i)
            if len(cv)<2:res.append(mc)
        return sum(res)-max(res) if len(res)>1 else res[0]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 8 行：`G=[[] for _ in range(n)]` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 7 行 `if n==1:return cost[0]`；第 29 行 `return mc,cv` |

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
    A["读题：夺回据点"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

