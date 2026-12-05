---
title: "3801. 合并有序列表的最小成本"
problem_id: "3801"
slug: "minimum-cost-to-merge-sorted-lists"
difficulty: "困难"
category: "动态规划"
tags: ["位运算", "数组", "双指针", "二分查找", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-cost-to-merge-sorted-lists/"
generated: "2026-12-05"
---

# 3801. 合并有序列表的最小成本

> **难度**：困难　**主题**：位运算 · 数组 · 双指针 · 二分查找 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-cost-to-merge-sorted-lists/)

## 一、题意与约束

给你一个二维整数数组 `lists`，其中每个 `lists[i]` 是一个按照 <strong>非递减顺序</strong>排序的非空整数数组。

你可以 <strong>重复</strong>选择两个列表 `a = lists[i]` 和 `b = lists[j]`（`i != j`），并将它们合并。合并 `a` 和 `b` 的 <strong>成本</strong>为：

`len(a) + len(b) + abs(median(a) - median(b))`，其中 `len` 和 `median` 分别表示列表的长度和中位数。

合并 `a` 和 `b` 后，从 `lists` 中移除 `a` 和 `b`，并将新的合并后<strong>有序列表</strong>（元素按从小到大排列）插入到 `lists` 中的<strong>任意</strong>位置。重复此过程直到只剩下<strong>一个</strong> 列表。

返回将所有列表合并为一个有序列表所需的<strong>最小总成本</strong>。

数组的 <strong>中位数</strong> 是指排序后位于中间的元素。如果数组元素数量为偶数，则取左侧中间元素。

<strong>示例 1：</strong>

<strong>输入:</strong> lists = [[1,3,5],[2,4],[6,7,8]]

<strong>输出:</strong> 18

<strong>解释:</strong>

合并 `a = [1, 3, 5]` 和 `b = [2, 4]`：

- `len(a) = 3`，`len(b) = 2`

- `median(a) = 3`，`median(b) = 2`

- `cost = len(a) + len(b) + abs(median(a) - median(b)) = 3 + 2 + abs(3 - 2) = 6`

此时 `lists` 变为 `[[1, 2, 3, 4, 5], [6, 7, 8]]`。

合并 `a = [1, 2, 3, 4, 5]` 和 `b = [6, 7, 8]`：

- `len(a) = 5`，`len(b) = 3`

- `median(a) = 3`，`median(b) = 7`

- `cost = len(a) + len(b) + abs(median(a) - median(b)) = 5 + 3 + abs(3 - 7) = 12`

此时 `lists` 变为 `[[1, 2, 3, 4, 5, 6, 7, 8]]`，总成本为 `6 + 12 = 18`。

<strong>示例 2：</strong>

<strong>输入:</strong> lists = [[1,1,5],[1,4,7,8]]

<strong>输出:</strong> 10

<strong>解释:</strong>

合并 `a = [1, 1, 5]` 和 `b = [1, 4, 7, 8]`：

- `len(a) = 3`，`len(b) = 4`

- `median(a) = 1`，`median(b) = 4`

- `cost = len(a) + len(b) + abs(median(a) - median(b)) = 3 + 4 + abs(1 - 4) = 10`

此时 `lists` 变为 `[[1, 1, 1, 4, 5, 7, 8]]`，总成本为 10。

<strong>示例 3：</strong>

<strong>输入:</strong> lists = [[1],[3]]

<strong>输出:</strong> 4

<strong>解释:</strong>

合并 `a = [1]` 和 `b = [3]`：

- `len(a) = 1`，`len(b) = 1`

- `median(a) = 1`，`median(b) = 3`

- `cost = len(a) + len(b) + abs(median(a) - median(b)) = 1 + 1 + abs(1 - 3) = 4`

此时 `lists` 变为 `[[1, 3]]`，总成本为 4。

<strong>示例 4：</strong>

<strong>输入:</strong> lists = [[1],[1]]

<strong>输出:</strong> 2

<strong>解释:</strong>

总成本为 `len(a) + len(b) + abs(median(a) - median(b)) = 1 + 1 + abs(1 - 1) = 2`。

<strong>提示：</strong>

- `2 <= lists.length <= 12`

- `1 <= lists[i].length <= 500`

- `-10⁹<= lists[i][j] <= 10⁹`

- `lists[i]` 按照非递减顺序排序。

- `lists[i].length` 的总和不超过 2000。

## 二、思考过程

先抓住题目的对象与目标：**合并有序列表的最小成本**。它被标记为「位运算、数组、双指针、二分查找」，难度为「困难」。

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
from typing import List

class Solution:
    def minMergeCost(self, lists: List[List[int]]) -> int:
        n = len(lists)
        full = (1 << n) - 1
        merged = [None] * (full + 1)
        for i in range(n):
            merged[1 << i] = lists[i]

        def merge(a, b):
            i = j = 0
            la, lb = len(a), len(b)
            out = []
            while i < la and j < lb:
                if a[i] <= b[j]:
                    out.append(a[i]); i += 1
                else:
                    out.append(b[j]); j += 1
            if i < la:
                out.extend(a[i:])
            if j < lb:
                out.extend(b[j:])
            return out

        for mask in range(1, full + 1):
            if merged[mask] is None:
                lb = mask & -mask
                merged[mask] = merge(merged[mask ^ lb], merged[lb])

        length = [0] * (full + 1)
        med = [0] * (full + 1)
        for mask in range(1, full + 1):
            arr = merged[mask]
            length[mask] = len(arr)
            med[mask] = arr[(len(arr) - 1) // 2]

        INF = 10**30
        dp = [INF] * (full + 1)
        for i in range(n):
            dp[1 << i] = 0
        for mask in range(1, full + 1):
            if mask & (mask - 1) == 0:
                continue
            lb = mask & -mask
            rest = mask ^ lb
            sub = rest
            best = INF
            while True:
                A = sub | lb
                B = mask ^ A
                if B:
                    c = dp[A] + dp[B] + length[mask] + abs(med[A] - med[B])
                    if c < best:
                        best = c
                if sub == 0:
                    break
                sub = (sub - 1) & rest
            dp[mask] = best
        return dp[full]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 8 行：`for i in range(n):` |
| 分支 | 9 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 24 行 `return out`；第 60 行 `return dp[full]` |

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
    A["读题：合并有序列表的最小成本"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

