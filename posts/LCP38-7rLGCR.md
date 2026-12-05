---
title: "LCP 38. 守卫城堡"
problem_id: "LCP 38"
slug: "7rLGCR"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "动态规划", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/7rLGCR/"
generated: "2026-12-05"
---

# LCP 38. 守卫城堡

> **难度**：困难　**主题**：数组 · 动态规划 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/7rLGCR/)

## 一、题意与约束

城堡守卫游戏的胜利条件为使恶魔无法从出生点到达城堡。游戏地图可视作 `2*N` 的方格图，记作字符串数组 `grid`，其中：
- `"."` 表示恶魔可随意通行的平地；
- `"#"` 表示恶魔不可通过的障碍物，玩家可通过在 **平地** 上设置障碍物，即将 `"."` 变为 `"#"` 以阻挡恶魔前进；
- `"S"` 表示恶魔出生点，将有大量的恶魔该点生成，恶魔可向上/向下/向左/向右移动，且无法移动至地图外；
- `"P"` 表示瞬移点，移动到 `"P"` 点的恶魔可被传送至任意一个 `"P"` 点，也可选择不传送；
- `"C"` 表示城堡。

然而在游戏中用于建造障碍物的金钱是有限的，请返回玩家最少需要放置几个障碍物才能获得胜利。若无论怎样放置障碍物均无法获胜，请返回 `-1`。

**注意：**
- 地图上可能有一个或多个出生点
- 地图上有且只有一个城堡

**示例 1**
>输入：`grid = ["S.C.P#P.", ".....#.S"]`
>
>输出：`3`
>
>解释：至少需要放置三个障碍物
![image.png](https://pic.leetcode.cn/1614828255-uuNdNJ-image.png)

**示例 2：**
>输入：`grid = ["SP#P..P#PC#.S", "..#P..P####.#"]`
>
>输出：`-1`
>
>解释：无论怎样修筑障碍物，均无法阻挡最左侧出生的恶魔到达城堡位置
![image.png](https://pic.leetcode.cn/1614828208-oFlpVs-image.png)

**示例 3：**
>输入：`grid = ["SP#.C.#PS", "P.#...#.P"]`
>
>输出：`0`
>
>解释：无需放置障碍物即可获得胜利
![image.png](https://pic.leetcode.cn/1614828242-oveClu-image.png)

**示例 4：**
>输入：`grid = ["CP.#.P.", "...S..S"]`
>
>输出：`4`
>
>解释：至少需要放置 4 个障碍物，示意图为放置方法之一
![image.png](https://pic.leetcode.cn/1614828218-sIAYkb-image.png)

**提示：**
- `grid.length == 2`
- `2 <= grid[0].length == grid[1].length <= 10^4`
- `grid[i][j]` 仅包含字符 `"."`、`"#"`、`"C"`、`"P"`、`"S"`

## 二、思考过程

先抓住题目的对象与目标：**守卫城堡**。它被标记为「数组、动态规划、矩阵」，难度为「困难」。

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
import sys
sys.setrecursionlimit(300000)
class Solution:
    def guardCastle(self, grid) -> int:
        R=len(grid);C=len(grid[0]);INF=10**8
        ids=[[-1]*C for _ in range(R)];K=0
        for r in range(R):
            for c in range(C):
                if grid[r][c]!='#':ids[r][c]=K;K+=1
        SRC=2*K;SNK=SRC+1;PORT=SNK+1;N=PORT+1
        g=[[] for _ in range(N)]
        def add(u,v,c):
            g[u].append([v,c,len(g[v])]);g[v].append([u,0,len(g[u])-1])
        for r in range(R):
            for c in range(C):
                if ids[r][c]<0:continue
                k=ids[r][c];u=2*k;v=u+1
                add(u,v,1 if grid[r][c]=='.' else INF)
                if grid[r][c]=='S':add(SRC,u,INF)
                elif grid[r][c]=='C':add(v,SNK,INF)
                elif grid[r][c]=='P':add(v,PORT,INF);add(PORT,u,INF)
                for dr,dc in ((1,0),(-1,0),(0,1),(0,-1)):
                    nr,nc=r+dr,c+dc
                    if 0<=nr<R and 0<=nc<C and ids[nr][nc]>=0:
                        add(v,2*ids[nr][nc],INF)
        level=[0]*N;it=[0]*N
        def bfs():
            for i in range(N):level[i]=-1
            level[SRC]=0;q=deque([SRC])
            while q:
                u=q.popleft()
                for e in g[u]:
                    if e[1]>0 and level[e[0]]<0:
                        level[e[0]]=level[u]+1
                        if e[0]==SNK:return True
                        q.append(e[0])
            return level[SNK]>=0
        def dfs(u,f):
            if u==SNK:return f
            gu=g[u]
            while it[u]<len(gu):
                e=gu[it[u]]
                if e[1]>0 and level[e[0]]==level[u]+1:
                    d=dfs(e[0],f if f<e[1] else e[1])
                    if d:e[1]-=d;g[e[0]][e[2]][1]+=d;return d
                it[u]+=1
            return 0
        flow=0
        while flow<INF and bfs():
            for i in range(N):it[i]=0
            while flow<INF:
                f=dfs(SRC,INF)
                if not f:break
                flow+=f
        return -1 if flow>=INF else flow

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 14 处循环；首个循环在第 7 行：`ids=[[-1]*C for _ in range(R)];K=0` |
| 分支 | 15 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；队列控制搜索顺序；搜索函数展开状态空间 |
| 返回 | 第 36 行 `if e[0]==SNK:return True`；第 38 行 `return level[SNK]>=0` |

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
    A["读题：守卫城堡"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

