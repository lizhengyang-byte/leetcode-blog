---
title: "675. 为高尔夫比赛砍树"
problem_id: "675"
slug: "cut-off-trees-for-golf-event"
difficulty: "困难"
category: "堆与有序集合"
tags: ["广度优先搜索", "数组", "矩阵", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/cut-off-trees-for-golf-event/"
generated: "2026-12-04"
---

# 675. 为高尔夫比赛砍树

> **难度**：困难　**主题**：广度优先搜索 · 数组 · 矩阵 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/cut-off-trees-for-golf-event/)

## 一、题意与约束

你被请来给一个要举办高尔夫比赛的树林砍树。树林由一个 `m x n` 的矩阵表示， 在这个矩阵中：

- `0` 表示障碍，无法触碰

- `1` 表示地面，可以行走

- `比 1 大的数` 表示有树的单元格，可以行走，数值表示树的高度

每一步，你都可以向上、下、左、右四个方向之一移动一个单位，如果你站的地方有一棵树，那么你可以决定是否要砍倒它。

你需要按照树的高度从低向高砍掉所有的树，每砍过一颗树，该单元格的值变为 `1`（即变为地面）。

你将从 `(0, 0)` 点开始工作，返回你砍完所有树需要走的最小步数。 如果你无法砍完所有的树，返回 `-1` 。

可以保证的是，没有两棵树的高度是相同的，并且你至少需要砍倒一棵树。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2020/11/26/trees1.jpg)

```
输入：forest = [[1,2,3],[0,0,4],[7,6,5]]
输出：6
解释：沿着上面的路径，你可以用 6 步，按从最矮到最高的顺序砍掉这些树。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2020/11/26/trees2.jpg)

```
输入：forest = [[1,2,3],[0,0,0],[7,6,5]]
输出：-1
解释：由于中间一行被障碍阻塞，无法访问最下面一行中的树。
```

<strong>示例 3：</strong>

```
输入：forest = [[2,3,4],[0,0,5],[8,7,6]]
输出：6
解释：可以按与示例 1 相同的路径来砍掉所有的树。
(0,0) 位置的树，可以直接砍去，不用算步数。
```

<strong>提示：</strong>

- `m == forest.length`

- `n == forest[i].length`

- `1 <= m, n <= 50`

- `0 <= forest[i][j] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**为高尔夫比赛砍树**。它被标记为「广度优先搜索、数组、矩阵、堆」，难度为「困难」。

第一层思考：每次只需要当前最小/最大候选，而不需要完整排序。堆用局部有序性换取更低的维护成本；有序集合则支持排名与前后驱查询。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **堆与有序集合**。形式化建模如下：

堆维护偏序：父节点不大于（或不小于）子节点。插入与删除堆顶的代价为 $O(\log n)$，取极值为 $O(1)$。若只需前 $k$ 个候选，保留大小为 $k$ 的堆即可把空间压到 $O(k)$。

![堆与有序集合结构示意图](../assets/diagrams/heap.svg)

*图：局部堆序：堆顶始终是当前最优候选。*

## 四、算法设计

1. 选择极值方向
2. 维护容量或堆序
3. 弹出无效候选
4. 取堆顶作为答案

## 五、代码实现

```python3
class Solution:
    def cutOffTree(self, forest: List[List[int]]) -> int:
        m, n = len(forest), len(forest[0])
        trees = sorted((forest[i][j], i, j) for i in range(m) for j in range(n) if forest[i][j] > 1)
        from collections import deque

        def bfs(sx, sy, tx, ty):
            if sx == tx and sy == ty:
                return 0
            seen = [[False]*n for _ in range(m)]
            seen[sx][sy] = True
            q = deque([(sx, sy, 0)])
            while q:
                x, y, d = q.popleft()
                for a, b in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                    if 0 <= a < m and 0 <= b < n and not seen[a][b] and forest[a][b] != 0:
                        if a == tx and b == ty:
                            return d + 1
                        seen[a][b] = True
                        q.append((a, b, d+1))
            return -1

        x = y = 0
        total = 0
        for _, i, j in trees:
            d = bfs(x, y, i, j)
            if d < 0:
                return -1
            total += d
            x, y = i, j
        return total

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 4 行：`trees = sorted((forest[i][j], i, j) for i in range(m) for j in range(n) if forest[i][j] > ` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 队列控制搜索顺序；搜索函数展开状态空间 |
| 返回 | 第 9 行 `return 0`；第 18 行 `return d + 1` |

代码的骨架是“维护 堆与有序集合 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

堆序保证堆顶是当前极值；每次弹出后下沉恢复堆序，因此连续取出的序列单调。

## 八、复杂度分析

- **时间**：O(n log n)（堆操作）或 O(n log k)
- **空间**：O(n) 或 O(k)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 堆顶为空
- 相同优先级元素的稳定性
- 容量 k 大于元素数

## 十、算法地图

```mermaid
flowchart LR
    A["读题：为高尔夫比赛砍树"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

