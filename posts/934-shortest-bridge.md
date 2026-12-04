---
title: "934. 最短的桥"
problem_id: "934"
slug: "shortest-bridge"
difficulty: "中等"
category: "回溯与搜索"
tags: ["深度优先搜索", "广度优先搜索", "数组", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/shortest-bridge/"
generated: "2026-12-04"
---

# 934. 最短的桥

> **难度**：中等　**主题**：深度优先搜索 · 广度优先搜索 · 数组 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/shortest-bridge/)

## 一、题意与约束

给你一个大小为 `n x n` 的二元矩阵 `grid` ，其中 `1` 表示陆地，`0` 表示水域。

<strong>岛</strong> 是由四面相连的 `1` 形成的一个最大组，即不会与非组内的任何其他 `1` 相连。`grid` 中 <strong>恰好存在两座岛</strong> 。

你可以将任意数量的 `0` 变为 `1` ，以使两座岛连接起来，变成 <strong>一座岛</strong> 。

返回必须翻转的 `0` 的最小数目。

<strong>示例 1：</strong>

```
输入：grid = [[0,1],[1,0]]
输出：1
```

<strong>示例 2：</strong>

```
输入：grid = [[0,1,0],[0,0,0],[0,0,1]]
输出：2
```

<strong>示例 3：</strong>

```
输入：grid = [[1,1,1,1,1],[1,0,0,0,1],[1,0,1,0,1],[1,0,0,0,1],[1,1,1,1,1]]
输出：1
```

<strong>提示：</strong>

- `n == grid.length == grid[i].length`

- `2 <= n <= 100`

- `grid[i][j]` 为 `0` 或 `1`

- `grid` 中恰有两个岛

## 二、思考过程

先抓住题目的对象与目标：**最短的桥**。它被标记为「深度优先搜索、广度优先搜索、数组、矩阵」，难度为「中等」。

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
    def shortestBridge(self, A):
        from collections import deque
        n = len(A)
        si = sj = -1
        for i in range(n):
            for j in range(n):
                if A[i][j] == 1:
                    si, sj = i, j
                    break
            if si != -1:
                break
        island = {(si, sj)}
        q = deque([(si, sj)])
        while q:
            x, y = q.popleft()
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < n and 0 <= ny < n and A[nx][ny] == 1 and (nx, ny) not in island:
                    island.add((nx, ny))
                    q.append((nx, ny))
        dist = 0
        frontier = list(island)
        visited = set(island)
        while frontier:
            nxt = []
            for x, y in frontier:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < n and 0 <= ny < n and (nx, ny) not in visited:
                        if A[nx][ny] == 1:
                            return dist
                        visited.add((nx, ny))
                        nxt.append((nx, ny))
            frontier = nxt
            dist += 1
        return dist

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 6 行：`for i in range(n):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 32 行 `return dist`；第 37 行 `return dist` |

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
    A["读题：最短的桥"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

