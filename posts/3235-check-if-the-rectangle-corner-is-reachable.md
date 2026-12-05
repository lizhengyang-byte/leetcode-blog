---
title: "3235. 判断矩形的两个角落是否可达"
problem_id: "3235"
slug: "check-if-the-rectangle-corner-is-reachable"
difficulty: "困难"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "并查集", "几何", "数组", "数学"]
language: "Python 3"
source: "https://leetcode.cn/problems/check-if-the-rectangle-corner-is-reachable/"
generated: "2026-12-05"
---

# 3235. 判断矩形的两个角落是否可达

> **难度**：困难　**主题**：深度优先搜索 · 广度优先搜索 · 并查集 · 几何 · 数组 · 数学　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/check-if-the-rectangle-corner-is-reachable/)

## 一、题意与约束

给你两个正整数 `xCorner` 和 `yCorner` 和一个二维整数数组 `circles` ，其中 `circles[i] = [x<sub>i</sub>, y<sub>i</sub>, r<sub>i</sub>]` 表示一个圆心在 `(x<sub>i</sub>, y<sub>i</sub>)` 半径为 `r<sub>i</sub>` 的圆。

坐标平面内有一个左下角在原点，右上角在 `(xCorner, yCorner)` 的矩形。你需要判断是否存在一条从左下角到右上角的路径满足：路径 <strong>完全</strong> 在矩形内部，<strong>不会</strong> 触碰或者经过 <strong>任何</strong> 圆的内部和边界，同时 <strong>只</strong> 在起点和终点接触到矩形。

如果存在这样的路径，请你返回 `true` ，否则返回 `false` 。

<strong>示例 1：</strong>

<strong>输入：</strong>X = 3, Y = 4, circles = [[2,1,1]]

<strong>输出：</strong>true

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/05/18/example2circle1.png)

黑色曲线表示一条从 `(0, 0)` 到 `(3, 4)` 的路径。

<strong>示例 2：</strong>

<strong>输入：</strong>X = 3, Y = 3, circles = [[1,1,2]]

<strong>输出：</strong>false

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/05/18/example1circle.png)

不存在从 `(0, 0)` 到 `(3, 3)` 的路径。

<strong>示例 3：</strong>

<strong>输入：</strong>X = 3, Y = 3, circles = [[2,1,1],[1,2,1]]

<strong>输出：</strong>false

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/05/18/example0circle.png)

不存在从 `(0, 0)` 到 `(3, 3)` 的路径。

<strong>示例 4：</strong>

<strong>输入：</strong>X = 4, Y = 4, circles = [[5,5,1]]

<strong>输出：</strong>true

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/08/04/rectangles.png)

<strong>提示：</strong>

- `3 <= xCorner, yCorner <= 10⁹`

- `1 <= circles.length <= 1000`

- `circles[i].length == 3`

- `1 <= x<sub>i</sub>, y<sub>i</sub>, r<sub>i</sub><= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**判断矩形的两个角落是否可达**。它被标记为「深度优先搜索、广度优先搜索、并查集、几何」，难度为「困难」。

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
    def canReachCorner(self, X: int, Y: int, circles: list[list[int]]) -> bool:
        n=len(circles);fa=list(range(n+2))
        def find(x):
            while fa[x]!=x:
                fa[x]=fa[fa[x]];x=fa[x]
            return x
        def merge(a,b):
            ra,rb=find(a),find(b)
            if ra!=rb: fa[ra]=rb
        def inc(x,y,cx,cy,r):
            return (x-cx)**2+(y-cy)**2<=r*r
        for i,(x,y,r) in enumerate(circles):
            if inc(0,0,x,y,r) or inc(X,Y,x,y,r): return False
        for i,(x1,y1,r1) in enumerate(circles):
            for j in range(i+1,n):
                x2,y2,r2=circles[j]
                if (x1-x2)**2+(y1-y2)**2<=(r1+r2)**2:
                    if x1*r2+x2*r1 < (r1+r2)*X and y1*r2+y2*r1 < (r1+r2)*Y:
                        merge(i,j)
        for i,(x,y,r) in enumerate(circles):
            if (y<=Y and x<=r) or (y>Y and inc(0,Y,x,y,r)): merge(i,n)
            if (x<=X and abs(y-Y)<=r) or (x>X and inc(X,Y,x,y,r)): merge(i,n)
            if (y<=Y and abs(x-X)<=r) or (y>Y and inc(X,Y,x,y,r)): merge(i,n+1)
            if (x<=X and y<=r) or (y>Y and inc(X,0,x,y,r)): merge(i,n+1)
        return find(n)!=find(n+1)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 5 行：`while fa[x]!=x:` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 7 行 `return x`；第 12 行 `return (x-cx)**2+(y-cy)**2<=r*r` |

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
    A["读题：判断矩形的两个角落是否可达"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

