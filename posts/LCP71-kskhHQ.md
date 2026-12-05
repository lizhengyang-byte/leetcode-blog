---
title: "LCP 71. 集水器"
problem_id: "LCP 71"
slug: "kskhHQ"
difficulty: "困难"
category: "图论"
tags: ["并查集", "数组", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/kskhHQ/"
generated: "2026-12-05"
---

# LCP 71. 集水器

> **难度**：困难　**主题**：并查集 · 数组 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/kskhHQ/)

## 一、题意与约束

字符串数组 `shape` 描述了一个二维平面中的矩阵形式的集水器，`shape[i][j]` 表示集水器的第 `i` 行 `j` 列为：
- `'l'`表示向左倾斜的隔板（即从左上到右下）；
- `'r'`表示向右倾斜的隔板（即从左下到右上）；
- `'.'` 表示此位置没有隔板
![image.png](https://pic.leetcode.cn/1664424667-wMnPja-image.png){:width=200px}

已知当隔板构成存储容器可以存水，每个方格代表的蓄水量为 `2`。集水器初始浸泡在水中，除内部密闭空间外，所有位置均被水填满。
现将其从水中竖直向上取出，请返回集水器最终的蓄水量。

**注意：**
- 隔板具有良好的透气性，因此空气可以穿过隔板，但水无法穿过

**示例 1：**
> 输入：
> `shape = ["....rl","l.lr.r",".l..r.","..lr.."]`
>
> 输出：`18`
>
> 解释：如下图所示，由于空气会穿过隔板，因此红框区域没有水
![image.png](https://pic.leetcode.cn/1664436239-eyYxeP-image.png){:width="280px"}

**示例 2：**
> 输入：
> `shape = [".rlrlrlrl","ll..rl..r",".llrrllrr","..lr..lr."]`
> 输出：`18`
>
> 解释：如图所示。由于红框右侧未闭合，因此多余的水会从该处流走。
![image.png](https://pic.leetcode.cn/1664436082-SibVMv-image.png){:width="400px"}

**示例 3：**
> 输入：
> `shape = ["rlrr","llrl","llr."]`
> 输出：`6`
>
> 解释：如图所示。
![image.png](https://pic.leetcode.cn/1664424855-dwpUHO-image.png){:width="230px"}

**示例 4：**
> 输入：
> `shape = ["...rl...","..r..l..",".r.rl.l.","r.r..l.l","l.l..rl.",".l.lr.r.","..l..r..","...lr..."]`
>
> 输出：`30`
>
> 解释：如下图所示。由于中间为内部密闭空间，无法蓄水。
![image.png](https://pic.leetcode.cn/1664424894-mClEXh-image.png){:width="350px"}

**提示**：
- `1 <= shape.length <= 50`
- `1 <= shape[i].length <= 50`
- `shape[i][j]` 仅为 `'l'`、`'r'` 或 `'.'`

## 二、思考过程

先抓住题目的对象与目标：**集水器**。它被标记为「并查集、数组、矩阵」，难度为「困难」。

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
    def reservoir(self, shape: List[str]) -> int:
        n,m=len(shape),len(shape[0])
        u=[[0]*(m+2) for _ in range(n+1)];d=[[0]*(m+2) for _ in range(n+1)]
        l=[[0]*(m+2) for _ in range(n+1)];r=[[0]*(m+2) for _ in range(n+1)]
        c=1
        for i in range(n):
            for j in range(1,m+1):
                u[i][j]=c;c+=1;d[i][j]=c;c+=1;l[i][j]=c;c+=1;r[i][j]=c;c+=1
        fa=list(range(c))
        def find(x):
            while fa[x]!=x:
                fa[x]=fa[fa[x]];x=fa[x]
            return x
        def merge(x,y):
            x=find(x);y=find(y)
            if x!=y:fa[x]=y
        ok=[False]*c
        for i in range(n-1,-1,-1):
            for j in range(m+1):merge(r[i][j],l[i][j+1])
            for j,typ in enumerate(shape[i],1):
                merge(d[i][j],u[i+1][j])
                if typ=='.':
                    merge(l[i][j],u[i][j]);merge(l[i][j],d[i][j]);merge(l[i][j],r[i][j])
                elif typ=='l':
                    merge(l[i][j],d[i][j]);merge(r[i][j],u[i][j])
                else:
                    merge(l[i][j],u[i][j]);merge(r[i][j],d[i][j])
            for j in range(1,m+1):
                ok[l[i][j]]=find(l[i][j])!=find(0)
                ok[r[i][j]]=find(r[i][j])!=find(0)
                ok[u[i][j]]=find(u[i][j])!=find(0)
                ok[d[i][j]]=find(d[i][j])!=find(0)
        for j in range(1,m+1):merge(u[0][j],0)
        ans=0
        for i,b in enumerate(ok):
            if b and find(i)==find(0):ans+=1
        return ans//2

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 11 处循环；首个循环在第 5 行：`u=[[0]*(m+2) for _ in range(n+1)];d=[[0]*(m+2) for _ in range(n+1)]` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 15 行 `return x`；第 39 行 `return ans//2` |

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
    A["读题：集水器"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

