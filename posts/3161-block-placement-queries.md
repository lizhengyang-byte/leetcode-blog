---
title: "3161. 物块放置查询"
problem_id: "3161"
slug: "block-placement-queries"
difficulty: "困难"
category: "二分查找"
tags: ["树状数组", "线段树", "数组", "二分查找", "有序集合"]
language: "Python 3"
source: "https://leetcode.cn/problems/block-placement-queries/"
generated: "2026-12-05"
---

# 3161. 物块放置查询

> **难度**：困难　**主题**：树状数组 · 线段树 · 数组 · 二分查找 · 有序集合　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/block-placement-queries/)

## 一、题意与约束

有一条无限长的数轴，原点在 0 处，沿着 x 轴 <strong>正</strong> 方向无限延伸。

给你一个二维数组 `queries` ，它包含两种操作：

- 操作类型 1 ：`queries[i] = [1, x]` 。在距离原点 `x` 处建一个障碍物。数据保证当操作执行的时候，位置 `x` 处 <strong>没有</strong> 任何障碍物。

- 操作类型 2 ：`queries[i] = [2, x, sz]` 。判断在数轴范围 `[0, x]` 内是否可以放置一个长度为 `sz` 的物块，这个物块需要 <strong>完全</strong> 放置在范围 `[0, x]` 内。如果物块与任何障碍物有重合，那么这个物块 <strong>不能</strong> 被放置，但物块可以与障碍物刚好接触。注意，你只是进行查询，并 <strong>不是</strong> 真的放置这个物块。每个查询都是相互独立的。

请你返回一个 boolean 数组`results` ，如果第 `i` 个操作类型 2 的操作你可以放置物块，那么 `results[i]` 为 `true` ，否则为 `false` 。

<strong>示例 1：</strong>

<strong>输入：</strong>queries = [[1,2],[2,3,3],[2,3,1],[2,2,2]]

<strong>输出：</strong>[false,true,true]

<strong>解释：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/04/22/example0block.png)

</strong>

查询 0 ，在 `x = 2` 处放置一个障碍物。在 `x = 3` 之前任何大小不超过 2 的物块都可以被放置。

<strong>示例 2：</strong>

<strong>输入：</strong>queries = [[1,7],[2,7,6],[1,2],[2,7,5],[2,7,6]]

<strong>输出：</strong>[true,true,false]

<strong>解释：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/04/22/example1block.png)

</strong>

- 查询 0 在 `x = 7` 处放置一个障碍物。在 `x = 7` 之前任何大小不超过 7 的物块都可以被放置。

- 查询 2 在 `x = 2` 处放置一个障碍物。现在，在 `x = 7` 之前任何大小不超过 5 的物块可以被放置，`x = 2` 之前任何大小不超过 2 的物块可以被放置。

<strong>提示：</strong>

- `1 <= queries.length <= 15 * 10⁴`

- `2 <= queries[i].length <= 3`

- `1 <= queries[i][0] <= 2`

- `1 <= x, sz <= min(5 * 10⁴, 3 * queries.length)`

- 输入保证操作 1 中，`x` 处不会有障碍物。

- 输入保证至少有一个操作类型 2 。

## 二、思考过程

先抓住题目的对象与目标：**物块放置查询**。它被标记为「树状数组、线段树、数组、二分查找」，难度为「困难」。

第一层思考：答案空间具有单调性：若某个候选可行，则比它更保守的候选也可行（或反之）。于是不必逐项枚举，只需维护一个始终包含答案的区间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **二分查找**。形式化建模如下：

设候选域为有序集合 $A$，谓词 $P:A\to\lbrace 0,1\rbrace$ 单调：$P(x)=1\Rightarrow P(y)=1\ (y\ge x)$。二分维护区间 $[L,R]$，并保持“答案始终在区间内”的不变量：
$$L\le x^{*}<R,\qquad mid=\left\lfloor\frac{L+R}{2}\right\rfloor.$$
每轮排除一半，区间长度满足 $R-L\le 2^{-t}(R_0-L_0)$，故至多 $O(\log n)$ 轮。

![二分查找结构示意图](../assets/diagrams/binary.svg)

*图：区间折半：每轮排除一半候选。*

## 四、算法设计

1. 确定单调谓词
2. 设定闭/半开区间
3. 循环折半并保持不变量
4. 返回边界答案

## 五、代码实现

```python3
class Solution:
    def getResults(self, queries: list[list[int]]) -> list[bool]:
        M = max(q[1] for q in queries)
        size = 4 * (M + 2)
        first = [-1] * size
        last = [-1] * size
        gap = [0] * size

        def upd(o, l, r, p):
            if l == r:
                first[o] = last[o] = p
                gap[o] = 0
                return
            mid = (l + r) // 2
            if p <= mid:
                upd(o * 2, l, mid, p)
            else:
                upd(o * 2 + 1, mid + 1, r, p)
            a, b = o * 2, o * 2 + 1
            if first[a] == -1:
                first[o], last[o], gap[o] = first[b], last[b], gap[b]
            elif first[b] == -1:
                first[o], last[o], gap[o] = first[a], last[a], gap[a]
            else:
                first[o] = first[a]
                last[o] = last[b]
                gap[o] = max(gap[a], gap[b], first[b] - last[a])

        def qry(o, l, r, qr):
            if r <= qr:
                return first[o], last[o], gap[o]
            mid = (l + r) // 2
            if qr <= mid:
                return qry(o * 2, l, mid, qr)
            f1, l1, g1 = qry(o * 2, l, mid, qr)
            f2, l2, g2 = qry(o * 2 + 1, mid + 1, r, qr)
            if f1 == -1:
                return f2, l2, g2
            if f2 == -1:
                return f1, l1, g1
            return f1, l2, max(g1, g2, f2 - l1)

        res = []
        for q in queries:
            if q[0] == 1:
                upd(1, 0, M, q[1])
            else:
                x, sz = q[1], q[2]
                f, la, g = qry(1, 0, M, x)
                if f == -1:
                    best = x
                else:
                    best = max(f, g, x - la)
                res.append(best >= sz)
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 3 行：`M = max(q[1] for q in queries)` |
| 分支 | 14 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 13 行 `return`；第 31 行 `return first[o], last[o], gap[o]` |

代码的骨架是“维护 二分查找 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

不变量：答案始终位于当前区间。折半时被排除的一半不可能含答案，归纳得区间收敛到唯一答案。

## 八、复杂度分析

- **时间**：O(log n) 量级（每次把候选区间折半）
- **空间**：O(1) 或 O(log n)（取决于是否保留辅助数组）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 区间取闭还是半开
- `mid` 是否可能死循环
- 谓词等号边界

## 十、算法地图

```mermaid
flowchart LR
    A["读题：物块放置查询"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

