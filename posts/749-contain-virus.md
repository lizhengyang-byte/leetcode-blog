---
title: "749. 隔离病毒"
problem_id: "749"
slug: "contain-virus"
difficulty: "困难"
category: "回溯与搜索"
tags: ["深度优先搜索", "广度优先搜索", "数组", "矩阵", "模拟"]
language: "Python 3"
source: "https://leetcode.cn/problems/contain-virus/"
generated: "2026-12-05"
---

# 749. 隔离病毒

> **难度**：困难　**主题**：深度优先搜索 · 广度优先搜索 · 数组 · 矩阵 · 模拟　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/contain-virus/)

## 一、题意与约束

病毒扩散得很快，现在你的任务是尽可能地通过安装防火墙来隔离病毒。

假设世界由 `m x n` 的二维矩阵 `isInfected` 组成， `isInfected[i][j] == 0` 表示该区域未感染病毒，而 `isInfected[i][j] == 1` 表示该区域已感染病毒。可以在任意 2 个相邻单元之间的共享边界上安装一个防火墙（并且只有一个防火墙）。

每天晚上，病毒会从被感染区域向相邻未感染区域扩散，除非被防火墙隔离。现由于资源有限，每天你只能安装一系列防火墙来隔离其中一个被病毒感染的区域（一个区域或连续的一片区域），且该感染区域对未感染区域的威胁最大且 <strong>保证唯一</strong>。

你需要努力使得最后有部分区域不被病毒感染，如果可以成功，那么返回需要使用的防火墙个数; 如果无法实现，则返回在世界被病毒全部感染时已安装的防火墙个数。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/06/01/virus11-grid.jpg)

```
输入: isInfected = [[0,1,0,0,0,0,0,1],[0,1,0,0,0,0,0,1],[0,0,0,0,0,0,0,1],[0,0,0,0,0,0,0,0]]
输出: 10
解释:一共有两块被病毒感染的区域。
在第一天，添加 5 墙隔离病毒区域的左侧。病毒传播后的状态是:

第二天，在右侧添加 5 个墙来隔离病毒区域。此时病毒已经被完全控制住了。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/06/01/virus2-grid.jpg)

```
输入: isInfected = [[1,1,1],[1,0,1],[1,1,1]]
输出: 4
解释: 虽然只保存了一个小区域，但却有四面墙。
注意，防火墙只建立在两个不同区域的共享边界上。
```

<strong>示例 3:</strong>

```
输入: isInfected = [[1,1,1,0,0,0,0,0,0],[1,0,1,0,1,1,1,1,1],[1,1,1,0,0,0,0,0,0]]
输出: 13
解释: 在隔离右边感染区域后，隔离左边病毒区域只需要 2 个防火墙。
```

<strong>提示:</strong>

- `m == isInfected.length`

- `n == isInfected[i].length`

- `1 <= m, n <= 50`

- `isInfected[i][j]` is either `0` or `1`

- 在整个描述的过程中，总有一个相邻的病毒区域，它将在下一轮 <strong>严格地感染更多未受污染的方块</strong>

## 二、思考过程

先抓住题目的对象与目标：**隔离病毒**。它被标记为「深度优先搜索、广度优先搜索、数组、矩阵」，难度为「困难」。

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

class Solution:
    def containVirus(self, isInfected: list[list[int]]) -> int:
        g = [row[:] for row in isInfected]
        m, n = len(g), len(g[0])
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        walls = 0

        while True:
            visited = [[False] * n for _ in range(m)]
            regions = []
            for i in range(m):
                for j in range(n):
                    if g[i][j] == 1 and not visited[i][j]:
                        cells = []
                        frontier = set()
                        w = 0
                        stack = [(i, j)]
                        visited[i][j] = True
                        while stack:
                            x, y = stack.pop()
                            cells.append((x, y))
                            for dx, dy in dirs:
                                nx, ny = x + dx, y + dy
                                if 0 <= nx < m and 0 <= ny < n:
                                    if g[nx][ny] == 1 and not visited[nx][ny]:
                                        visited[nx][ny] = True
                                        stack.append((nx, ny))
                                    elif g[nx][ny] == 0:
                                        w += 1
                                        frontier.add((nx, ny))
                        regions.append((cells, frontier, w))
            if not regions:
                break
            regions.sort(key=lambda r: len(r[1]))
            target = regions[-1]
            if not target[1]:
                break
            walls += target[2]
            for x, y in target[0]:
                g[x][y] = -1
            for cells, frontier, _ in regions[:-1]:
                for x, y in frontier:
                    g[x][y] = 1
        return walls

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 10 处循环；首个循环在第 4 行：`g = [row[:] for row in isInfected]` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引；栈保存待处理状态 |
| 返回 | 第 45 行 `return walls` |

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
    A["读题：隔离病毒"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

