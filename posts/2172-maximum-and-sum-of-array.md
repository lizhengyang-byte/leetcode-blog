---
title: "2172. 数组的最大与和"
problem_id: "2172"
slug: "maximum-and-sum-of-array"
difficulty: "困难"
category: "动态规划"
tags: ["位运算", "数组", "动态规划", "位掩码"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-and-sum-of-array/"
generated: "2026-12-05"
---

# 2172. 数组的最大与和

> **难度**：困难　**主题**：位运算 · 数组 · 动态规划 · 位掩码　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-and-sum-of-array/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums` 和一个整数 `numSlots` ，满足`2 * numSlots >= n` 。总共有 `numSlots` 个篮子，编号为 `1` 到 `numSlots` 。

你需要把所有 `n` 个整数分到这些篮子中，且每个篮子 <strong>至多</strong> 有 2 个整数。一种分配方案的 <strong>与和</strong> 定义为每个数与它所在篮子编号的 <strong>按位与运算</strong> 结果之和。

- 比方说，将数字 `[1, 3]` 放入篮子 <strong>`1`</strong> 中，`[4, 6]` 放入篮子 <strong>`2`</strong> 中，这个方案的与和为 `(1 AND1) + (3 AND1) + (4 AND2) + (6 AND2) = 1 + 1 + 0 + 2 = 4` 。

请你返回将 `nums` 中所有数放入<em></em>`numSlots` 个篮子中的最大与和。

<strong>示例 1：</strong>

```
输入：nums = [1,2,3,4,5,6], numSlots = 3
输出：9
解释：一个可行的方案是 [1, 4] 放入篮子 1 中，[2, 6] 放入篮子 2 中，[3, 5] 放入篮子 3 中。
最大与和为 (1 AND 1) + (4 AND 1) + (2 AND 2) + (6 AND 2) + (3 AND 3) + (5 AND 3) = 1 + 0 + 2 + 2 + 3 + 1 = 9 。
```

<strong>示例 2：</strong>

```
输入：nums = [1,3,10,4,7,1], numSlots = 9
输出：24
解释：一个可行的方案是 [1, 1] 放入篮子 1 中，[3] 放入篮子 3 中，[4] 放入篮子 4 中，[7] 放入篮子 7 中，[10] 放入篮子 9 中。
最大与和为 (1 AND 1) + (1 AND 1) + (3 AND 3) + (4 AND 4) + (7 AND 7) + (10 AND 9) = 1 + 1 + 3 + 4 + 7 + 8 = 24 。
注意，篮子 2 ，5 ，6 和 8 是空的，这是允许的。
```

<strong>提示：</strong>

- `n == nums.length`

- `1 <= numSlots <= 9`

- `1 <= n <= 2 * numSlots`

- `1 <= nums[i] <= 15`

## 二、思考过程

先抓住题目的对象与目标：**数组的最大与和**。它被标记为「位运算、数组、动态规划、位掩码」，难度为「困难」。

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
    def maximumANDSum(self, nums: list[int], numSlots: int) -> int:
        n = len(nums)
        S = 0
        T = 1 + n + numSlots
        N = T + 1
        graph = [[] for _ in range(N)]

        def add(u, v, cap, cost):
            graph[u].append([v, cap, cost, len(graph[v])])
            graph[v].append([u, 0, -cost, len(graph[u]) - 1])

        for i in range(n):
            add(S, 1 + i, 1, 0)
            for r in range(numSlots):
                add(1 + i, 1 + n + r, 1, -(nums[i] & (r + 1)))
        for r in range(numSlots):
            add(1 + n + r, T, 2, 0)

        INF = 10 ** 9
        total = 0
        while True:
            dist = [INF] * N
            inq = [False] * N
            pv = [-1] * N
            pe = [-1] * N
            dist[S] = 0
            q = deque([S])
            inq[S] = True
            while q:
                u = q.popleft()
                inq[u] = False
                du = dist[u]
                for ei in range(len(graph[u])):
                    e = graph[u][ei]
                    if e[1] > 0 and du + e[2] < dist[e[0]]:
                        v = e[0]
                        dist[v] = du + e[2]
                        pv[v] = u
                        pe[v] = ei
                        if not inq[v]:
                            inq[v] = True
                            q.append(v)
            if dist[T] >= 0:
                break
            v = T
            while v != S:
                u = pv[v]
                e = graph[u][pe[v]]
                e[1] -= 1
                graph[v][e[3]][1] += 1
                v = u
            total += dist[T]
        return -total

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 10 行：`graph = [[] for _ in range(N)]` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；队列控制搜索顺序 |
| 返回 | 第 57 行 `return -total` |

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
    A["读题：数组的最大与和"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

