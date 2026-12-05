---
title: "2940. 找到 Alice 和 Bob 可以相遇的建筑"
problem_id: "2940"
slug: "find-building-where-alice-and-bob-can-meet"
difficulty: "困难"
category: "二分查找"
tags: ["栈", "树状数组", "线段树", "数组", "二分查找", "单调栈", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-building-where-alice-and-bob-can-meet/"
generated: "2026-12-05"
---

# 2940. 找到 Alice 和 Bob 可以相遇的建筑

> **难度**：困难　**主题**：栈 · 树状数组 · 线段树 · 数组 · 二分查找 · 单调栈 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-building-where-alice-and-bob-can-meet/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始的正整数数组 `heights` ，其中 `heights[i]` 表示第 `i` 栋建筑的高度。

如果一个人在建筑 `i` ，且存在 `i < j` 的建筑 `j` 满足 `heights[i] < heights[j]` ，那么这个人可以移动到建筑 `j` 。

给你另外一个数组 `queries` ，其中 `queries[i] = [a<sub>i</sub>, b<sub>i</sub>]` 。第 `i` 个查询中，Alice 在建筑 `a<sub>i</sub>` ，Bob 在建筑 `b<sub>i</sub>`<sub></sub>。

请你能返回一个数组 `ans` ，其中 `ans[i]` 是第 `i` 个查询中，Alice 和 Bob 可以相遇的 <strong>最左边的建筑</strong> 。如果对于查询 `i` ，Alice<em></em>和<em></em>Bob 不能相遇，令 `ans[i]` 为 `-1` 。

<strong>示例 1：</strong>

```
输入：heights = [6,4,8,5,2,7], queries = [[0,1],[0,3],[2,4],[3,4],[2,2]]
输出：[2,5,-1,5,2]
解释：第一个查询中，Alice 和 Bob 可以移动到建筑 2 ，因为 heights[0] < heights[2] 且 heights[1] < heights[2] 。
第二个查询中，Alice 和 Bob 可以移动到建筑 5 ，因为 heights[0] < heights[5] 且 heights[3] < heights[5] 。
第三个查询中，Alice 无法与 Bob 相遇，因为 Alice 不能移动到任何其他建筑。
第四个查询中，Alice 和 Bob 可以移动到建筑 5 ，因为 heights[3] < heights[5] 且 heights[4] < heights[5] 。
第五个查询中，Alice 和 Bob 已经在同一栋建筑中。
对于 ans[i] != -1 ，ans[i] 是 Alice 和 Bob 可以相遇的建筑中最左边建筑的下标。
对于 ans[i] == -1 ，不存在 Alice 和 Bob 可以相遇的建筑。
```

<strong>示例 2：</strong>

```
输入：heights = [5,3,8,2,6,1,4,6], queries = [[0,7],[3,5],[5,2],[3,0],[1,6]]
输出：[7,6,-1,4,6]
解释：第一个查询中，Alice 可以直接移动到 Bob 的建筑，因为 heights[0] < heights[7] 。
第二个查询中，Alice 和 Bob 可以移动到建筑 6 ，因为 heights[3] < heights[6] 且 heights[5] < heights[6] 。
第三个查询中，Alice 无法与 Bob 相遇，因为 Bob 不能移动到任何其他建筑。
第四个查询中，Alice 和 Bob 可以移动到建筑 4 ，因为 heights[3] < heights[4] 且 heights[0] < heights[4] 。
第五个查询中，Alice 可以直接移动到 Bob 的建筑，因为 heights[1] < heights[6] 。
对于 ans[i] != -1 ，ans[i] 是 Alice 和 Bob 可以相遇的建筑中最左边建筑的下标。
对于 ans[i] == -1 ，不存在 Alice 和 Bob 可以相遇的建筑。
```

<strong>提示：</strong>

- `1 <= heights.length <= 5 * 10⁴`

- `1 <= heights[i] <= 10⁹`

- `1 <= queries.length <= 5 * 10⁴`

- `queries[i] = [a<sub>i</sub>, b<sub>i</sub>]`

- `0 <= a<sub>i</sub>, b<sub>i</sub><= heights.length - 1`

## 二、思考过程

先抓住题目的对象与目标：**找到 Alice 和 Bob 可以相遇的建筑**。它被标记为「栈、树状数组、线段树、数组」，难度为「困难」。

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
    def leftmostBuildingQueries(self, heights: List[int], queries: List[List[int]]) -> List[int]:
        n = len(heights)
        size = 1
        while size < n:
            size *= 2
        seg = [-1] * (2 * size)
        for i in range(n):
            seg[size + i] = heights[i]
        for i in range(size - 1, 0, -1):
            a = seg[2 * i]
            b = seg[2 * i + 1]
            seg[i] = a if a > b else b
        def first_greater(start, h):
            if start >= n:
                return -1
            l = start + size
            r = n + size
            left_nodes = []
            right_nodes = []
            while l < r:
                if l & 1:
                    left_nodes.append(l)
                    l += 1
                if r & 1:
                    r -= 1
                    right_nodes.append(r)
                l //= 2
                r //= 2
            for node in left_nodes + right_nodes[::-1]:
                if seg[node] > h:
                    while node < size:
                        left = 2 * node
                        if seg[left] > h:
                            node = left
                        else:
                            node = left + 1
                    idx = node - size
                    return idx if idx < n else -1
            return -1
        ans = []
        for a, b in queries:
            if a > b:
                a, b = b, a
            if a == b:
                ans.append(a)
                continue
            if heights[a] < heights[b]:
                ans.append(b)
                continue
            ans.append(first_greater(b + 1, heights[a]))
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 6 行：`while size < n:` |
| 分支 | 11 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 17 行 `return -1`；第 40 行 `return idx if idx < n else -1` |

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
    A["读题：找到 Alice 和 Bob 可以相遇的建筑"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

