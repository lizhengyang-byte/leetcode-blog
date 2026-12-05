---
title: "LCP 13. 寻宝"
problem_id: "LCP 13"
slug: "xun-bao"
difficulty: "困难"
category: "动态规划"
tags: ["位运算", "广度优先搜索", "数组", "动态规划", "位掩码", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/xun-bao/"
generated: "2026-12-05"
---

# LCP 13. 寻宝

> **难度**：困难　**主题**：位运算 · 广度优先搜索 · 数组 · 动态规划 · 位掩码 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/xun-bao/)

## 一、题意与约束

我们得到了一副藏宝图，藏宝图显示，在一个迷宫中存在着未被世人发现的宝藏。

迷宫是一个二维矩阵，用一个字符串数组表示。它标识了唯一的入口（用 'S' 表示），和唯一的宝藏地点（用 'T' 表示）。但是，宝藏被一些隐蔽的机关保护了起来。在地图上有若干个机关点（用 'M' 表示），<strong>只有所有机关均被触发，才可以拿到宝藏。</strong>

要保持机关的触发，需要把一个重石放在上面。迷宫中有若干个石堆（用 'O' 表示），每个石堆都有<strong>无限</strong>个足够触发机关的重石。但是由于石头太重，我们一次只能搬<strong>一个</strong>石头到指定地点。

迷宫中同样有一些墙壁（用 '#' 表示），我们不能走入墙壁。剩余的都是可随意通行的点（用 '.' 表示）。石堆、机关、起点和终点（无论是否能拿到宝藏）也是可以通行的。

我们每步可以选择向上/向下/向左/向右移动一格，并且不能移出迷宫。搬起石头和放下石头不算步数。那么，从起点开始，我们最少需要多少步才能最后拿到宝藏呢？如果无法拿到宝藏，返回 -1 。

<strong>示例 1：</strong>

输入： ["S#O", "M..", "M.T"]

输出：16

解释：最优路线为： S->O, cost = 4, 去搬石头 O->第二行的M, cost = 3, M机关触发 第二行的M->O, cost = 3, 我们需要继续回去 O 搬石头。 O->第三行的M, cost = 4, 此时所有机关均触发 第三行的M->T, cost = 2，去T点拿宝藏。 总步数为16。 

![图片.gif](https://pic.leetcode.cn/6bfff669ad65d494cdc237bcedfec10a2b1ac2f2593c2bf97e9aecb41dc8a08b-%E5%9B%BE%E7%89%87.gif)

<strong>示例 2：</strong>

输入： ["S#O", "M.#", "M.T"]

输出：-1

解释：我们无法搬到石头触发机关

<strong>示例 3：</strong>

输入： ["S#O", "M.T", "M.."]

输出：17

解释：注意终点也是可以通行的。

<strong>限制：</strong>

- `1 <= maze.length <= 100`

- `1 <= maze[i].length <= 100`

- `maze[i].length == maze[j].length`

- S 和 T 有且只有一个

- 0 <= M的数量 <= 16

- 0 <= O的数量 <= 40，题目保证当迷宫中存在 M 时，一定存在至少一个 O 。

## 二、思考过程

先抓住题目的对象与目标：**寻宝**。它被标记为「位运算、广度优先搜索、数组、动态规划」，难度为「困难」。

第一层思考：把“求一个最优值/方案数”转成“求一组状态的值”。先确定最后一步从哪里来，再倒推状态转移；用表格保存重叠子问题的答案，避免重复搜索。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **动态规划**。形式化建模如下：

设状态集合为 $S$，$dp[s]$ 表示到达状态 $s$ 的最优值或方案数。转移写作
$$dp[s]=\operatorname*{opt}_{t\in \operatorname{pre}(s)}\lbrace dp[t]\oplus w(t,s)\rbrace,$$
其中 $\operatorname{pre}(s)$ 是前驱集合，$\oplus$ 依题意取加、取最小或计数相加。初始状态满足 $dp[s_0]=base$，最终答案是目标状态的值。

![动态规划结构示意图](../assets/diagrams/dp.svg)

*图：状态依赖图：先算前驱，再算当前状态。*

## 四、算法设计

1. 定义状态与答案的对应关系
2. 写出转移方程和初值
3. 按依赖顺序递推
4. 从目标状态取答案

## 五、代码实现

```python3
from collections import deque
class Solution:
    def minimalSteps(self, maze: list[str]) -> int:
        R=len(maze); C=len(maze[0])
        S=T=-1; M=[]; O=[]
        for i in range(R):
            for j,ch in enumerate(maze[i]):
                if ch=='S': S=(i,j)
                elif ch=='T': T=(i,j)
                elif ch=='M': M.append((i,j))
                elif ch=='O': O.append((i,j))
        special=[S,T]+M+O
        idx={p:i for i,p in enumerate(special)}
        dirs=((1,0),(-1,0),(0,1),(0,-1))
        INF=10**9
        def bfs(src):
            d=[[-1]*C for _ in range(R)]
            si,sj=src; d[si][sj]=0; q=deque([(si,sj)])
            while q:
                i,j=q.popleft(); nd=d[i][j]+1
                for di,dj in dirs:
                    x=i+di;y=j+dj
                    if 0<=x<R and 0<=y<C and maze[x][y]!='#' and d[x][y]<0:
                        d[x][y]=nd; q.append((x,y))
            return d
        dists=[]
        for p in special:
            dists.append(bfs(p))
        def dist(a,b):
            da=dists[idx[a]]
            v=da[b[0]][b[1]]
            return INF if v<0 else v
        if not M:
            v=dist(S,T); return -1 if v>=INF else v
        m=len(M); o=len(O); full=(1<<m)-1
        start=[INF]*m; end=[INF]*m
        # M to M via any O
        mm=[[INF]*m for _ in range(m)]
        for i in range(m):
            end[i]=dist(M[i],T)
            for j in range(m):
                mm[i][j]=INF
        for i in range(m):
            best=INF
            for oo in O:
                v=dist(S,oo)+dist(oo,M[i])
                if v<best: best=v
            start[i]=best
            for j in range(m):
                b=INF
                for oo in O:
                    v=dist(M[i],oo)+dist(oo,M[j])
                    if v<b: b=v
                mm[i][j]=b
        dp=[[INF]*m for _ in range(1<<m)]
        for i in range(m):
            if start[i]<INF: dp[1<<i][i]=start[i]
        for mask in range(1,1<<m):
            row=dp[mask]
            for i in range(m):
                v=row[i]
                if v>=INF: continue
                rem=full^mask
                while rem:
                    lb=rem&-rem; j=lb.bit_length()-1; rem-=lb
                    nv=v+mm[i][j]
                    if nv<dp[mask|lb][j]: dp[mask|lb][j]=nv
        ans=min(dp[full][i]+end[i] for i in range(m))
        return -1 if ans>=INF else ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 20 处循环；首个循环在第 6 行：`for i in range(R):` |
| 分支 | 14 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引；队列控制搜索顺序；搜索函数展开状态空间 |
| 返回 | 第 25 行 `return d`；第 32 行 `return INF if v<0 else v` |

代码的骨架是“维护 动态规划 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

归纳假设：所有前驱状态的最优值已正确。转移枚举了到达当前状态的最后一步，故不漏解；取最优或计数相加保持最优性/计数完备性。

## 八、复杂度分析

- **时间**：O(状态数 × 单状态转移数)，常见为 O(n)、O(n²) 或 O(n·W)
- **空间**：O(状态数)，可用滚动数组压缩

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 初始化是否覆盖空状态/长度为 1 的状态
- 转移顺序是否保证前驱先算
- 答案取最大值还是计数相加

## 十、算法地图

```mermaid
flowchart LR
    A["读题：寻宝"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

