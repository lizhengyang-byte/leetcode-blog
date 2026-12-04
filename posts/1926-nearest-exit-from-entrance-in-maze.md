---
title: "1926. 迷宫中离入口最近的出口"
problem_id: "1926"
slug: "nearest-exit-from-entrance-in-maze"
difficulty: "中等"
category: "回溯与搜索"
tags: ["广度优先搜索", "数组", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/nearest-exit-from-entrance-in-maze/"
generated: "2026-12-04"
---

# 1926. 迷宫中离入口最近的出口

> **难度**：中等　**主题**：广度优先搜索 · 数组 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/nearest-exit-from-entrance-in-maze/)

## 一、题意与约束

给你一个 `m x n` 的迷宫矩阵 `maze` （<strong>下标从 0 开始</strong>），矩阵中有空格子（用 `'.'` 表示）和墙（用 `'+'` 表示）。同时给你迷宫的入口 `entrance` ，用 `entrance = [entrance<sub>row</sub>, entrance<sub>col</sub>]` 表示你一开始所在格子的行和列。

每一步操作，你可以往 <strong>上</strong>，<strong>下</strong>，<strong>左</strong> 或者 <strong>右</strong> 移动一个格子。你不能进入墙所在的格子，你也不能离开迷宫。你的目标是找到离 `entrance` <strong>最近</strong> 的出口。<strong>出口</strong> 的含义是 `maze` <strong>边界</strong> 上的 <strong>空格子</strong>。`entrance` 格子 <strong>不算</strong> 出口。

请你返回从 `entrance` 到最近出口的最短路径的 <strong>步数</strong> ，如果不存在这样的路径，请你返回 `-1` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/06/04/nearest1-grid.jpg)

```
输入：maze = [["+","+",".","+"],[".",".",".","+"],["+","+","+","."]], entrance = [1,2]
输出：1
解释：总共有 3 个出口，分别位于 (1,0)，(0,2) 和 (2,3) 。
一开始，你在入口格子 (1,2) 处。
- 你可以往左移动 2 步到达 (1,0) 。
- 你可以往上移动 1 步到达 (0,2) 。
从入口处没法到达 (2,3) 。
所以，最近的出口是 (0,2) ，距离为 1 步。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/06/04/nearesr2-grid.jpg)

```
输入：maze = [["+","+","+"],[".",".","."],["+","+","+"]], entrance = [1,0]
输出：2
解释：迷宫中只有 1 个出口，在 (1,2) 处。
(1,0) 不算出口，因为它是入口格子。
初始时，你在入口与格子 (1,0) 处。
- 你可以往右移动 2 步到达 (1,2) 处。
所以，最近的出口为 (1,2) ，距离为 2 步。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/06/04/nearest3-grid.jpg)

```
输入：maze = [[".","+"]], entrance = [0,0]
输出：-1
解释：这个迷宫中没有出口。
```

<strong>提示：</strong>

- `maze.length == m`

- `maze[i].length == n`

- `1 <= m, n <= 100`

- `maze[i][j]` 要么是 `'.'` ，要么是 `'+'` 。

- `entrance.length == 2`

- `0 <= entrance<sub>row</sub>< m`

- `0 <= entrance<sub>col</sub>< n`

- `entrance` 一定是空格子。

## 二、思考过程

先抓住题目的对象与目标：**迷宫中离入口最近的出口**。它被标记为「广度优先搜索、数组、矩阵」，难度为「中等」。

第一层思考：把解空间看成一棵决策树：每层做一个选择，进入下一层，失败则撤销选择。剪枝的本质是提前证明某个分支不可能产生更优解。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **回溯与搜索**。形式化建模如下：

解空间是一棵决策树，根为空选择，深度为决策步数。搜索复杂度为
$$O\left(\sum_{d=0}^{D} b_d\right),$$
其中 $b_d$ 是第 $d$ 层有效分支数。剪枝通过证明“该子树不可能优于当前界”来减少 $b_d$。

![回溯与搜索结构示意图](../assets/diagrams/backtrack.svg)

*图：决策树：进入分支、失败撤销、剪枝提前否定。*

## 四、算法设计

1. 确定每层决策
2. 尝试候选并递归
3. 失败撤销
4. 达到目标更新答案/剪枝

## 五、代码实现

```python3
from collections import deque
class Solution:
    def nearestExit(self, maze, entrance):
        m=len(maze); n=len(maze[0]); si,sj=entrance
        q=deque([(si,sj,0)]); seen={(si,sj)}
        while q:
            i,j,d=q.popleft()
            if (i==0 or i==m-1 or j==0 or j==n-1) and (i,j)!=(si,sj): return d
            for di,dj in ((1,0),(-1,0),(0,1),(0,-1)):
                a,b=i+di,j+dj
                if 0<=a<m and 0<=b<n and maze[a][b]=='.' and (a,b) not in seen:
                    seen.add((a,b)); q.append((a,b,d+1))
        return -1
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 6 行：`while q:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 8 行 `if (i==0 or i==m-1 or j==0 or j==n-1) and (i,j)!=(si,sj): return`；第 13 行 `return -1` |

代码的骨架是“维护 回溯与搜索 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

搜索树覆盖全部决策组合；撤销操作恢复现场，保证不同分支互不污染；剪枝只删除可证明不优的分支。

## 八、复杂度分析

- **时间**：O(搜索树节点数)，最坏指数级；需靠剪枝控制
- **空间**：O(递归深度) 及状态存储

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 撤销是否完整
- 重复分支剪枝
- 递归终止条件

## 十、算法地图

```mermaid
flowchart LR
    A["读题：迷宫中离入口最近的出口"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

