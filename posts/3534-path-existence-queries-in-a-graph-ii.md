---
title: "3534. 针对图的路径存在性查询 II"
problem_id: "3534"
slug: "path-existence-queries-in-a-graph-ii"
difficulty: "困难"
category: "动态规划"
tags: ["贪心", "位运算", "图", "数组", "双指针", "二分查找", "动态规划", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/path-existence-queries-in-a-graph-ii/"
generated: "2026-12-05"
---

# 3534. 针对图的路径存在性查询 II

> **难度**：困难　**主题**：贪心 · 位运算 · 图 · 数组 · 双指针 · 二分查找 · 动态规划 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/path-existence-queries-in-a-graph-ii/)

## 一、题意与约束

给你一个整数 `n`，表示图中的节点数量，这些节点按从 `0` 到 `n - 1` 编号。

同时给你一个长度为 `n` 的整数数组 `nums`，以及一个整数 `maxDiff`。

如果满足 `|nums[i] - nums[j]| <= maxDiff`（即 `nums[i]` 和 `nums[j]` 的 <strong>绝对差</strong>至多为 `maxDiff`），则节点 `i` 和节点 `j` 之间存在一条 <strong>无向边</strong>。

此外，给你一个二维整数数组 `queries`。对于每个 `queries[i] = [u<sub>i</sub>, v<sub>i</sub>]`，找到节点 `u<sub>i</sub>` 和节点 `v<sub>i</sub>` 之间的 <strong>最短距离</strong>。如果两节点之间不存在路径，则返回 -1。

返回一个数组 `answer`，其中 `answer[i]` 是第 `i` 个查询的结果。

<strong>注意：</strong>节点之间的边是无权重（unweighted）的。

<strong>示例 1：</strong>

<strong>输入:</strong> n = 5, nums = [1,8,3,4,2], maxDiff = 3, queries = [[0,3],[2,4]]

<strong>输出:</strong> [1,1]

<strong>解释:</strong>

生成的图如下：

![题面示意图](https://pic.leetcode.cn/1745660620-PauXMH-4149example1drawio.png)

| 查询 | 最短路径 | 最短距离 |
| --- | --- | --- |
| [0, 3] | 0 → 3 | 1 |
| [2, 4] | 2 → 4 | 1 |

因此，输出为 `[1, 1]`。

<strong>示例 2：</strong>

<strong>输入:</strong> n = 5, nums = [5,3,1,9,10], maxDiff = 2, queries = [[0,1],[0,2],[2,3],[4,3]]

<strong>输出:</strong> [1,2,-1,1]

<strong>解释:</strong>

生成的图如下：

![题面示意图](https://pic.leetcode.cn/1745660627-mSVsDs-4149example2drawio.png)

| 查询 | 最短路径 | 最短距离 |
| --- | --- | --- |
| [0, 1] | 0 → 1 | 1 |
| [0, 2] | 0 → 1 → 2 | 2 |
| [2, 3] | 无 | -1 |
| [4, 3] | 3 → 4 | 1 |

因此，输出为 `[1, 2, -1, 1]`。

<strong>示例 3：</strong>

<strong>输入:</strong> n = 3, nums = [3,6,1], maxDiff = 1, queries = [[0,0],[0,1],[1,2]]

<strong>输出:</strong> [0,-1,-1]

<strong>解释:</strong>

由于以下原因，任意两个节点之间都不存在边：

- 节点 0 和节点 1：`|nums[0] - nums[1]| = |3 - 6| = 3 > 1`

- 节点 0 和节点 2：`|nums[0] - nums[2]| = |3 - 1| = 2 > 1`

- 节点 1 和节点 2：`|nums[1] - nums[2]| = |6 - 1| = 5 > 1`

因此，不存在任何可以到达其他节点的节点，输出为 `[0, -1, -1]`。

<strong>提示：</strong>

- `1 <= n == nums.length <= 10⁵`

- `0 <= nums[i] <= 10⁵`

- `0 <= maxDiff <= 10⁵`

- `1 <= queries.length <= 10⁵`

- `queries[i] == [u<sub>i</sub>, v<sub>i</sub>]`

- `0 <= u<sub>i</sub>, v<sub>i</sub>< n`

## 二、思考过程

先抓住题目的对象与目标：**针对图的路径存在性查询 II**。它被标记为「贪心、位运算、图、数组」，难度为「困难」。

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
class Solution:
    def pathExistenceQueries(self, n: int, nums: List[int], maxDiff: int, queries: List[List[int]]) -> List[int]:
        vals = sorted(set(nums))
        idxmap = {v: i for i, v in enumerate(vals)}
        m = len(vals)
        big = [0] * m
        for i in range(1, m):
            big[i] = big[i-1] + (1 if vals[i] - vals[i-1] > maxDiff else 0)
        nxt = [0] * m
        j = 0
        for i in range(m):
            if j < i: j = i
            while j + 1 < m and vals[j+1] - vals[i] <= maxDiff:
                j += 1
            nxt[i] = j
        LOG = 18
        up = [[0] * m for _ in range(LOG)]
        up[0] = nxt[:]
        for k in range(1, LOG):
            prev = up[k-1]
            up[k] = [prev[prev[i]] for i in range(m)]
        ans = []
        for u, v in queries:
            if nums[u] == nums[v]:
                ans.append(0 if u == v else 1); continue
            a = idxmap[nums[u]]; b = idxmap[nums[v]]
            if a == b:
                ans.append(0 if u == v else 1); continue
            if a > b: a, b = b, a
            if big[b] - big[a] > 0:
                ans.append(-1); continue
            pos = a; cnt = 0
            for k in range(LOG - 1, -1, -1):
                if up[k][pos] < b:
                    pos = up[k][pos]; cnt += 1 << k
            if nxt[pos] >= b:
                ans.append(cnt + 1)
            else:
                ans.append(-1)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 9 处循环；首个循环在第 4 行：`idxmap = {v: i for i, v in enumerate(vals)}` |
| 分支 | 11 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 40 行 `return ans` |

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
    A["读题：针对图的路径存在性查询 II"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

