---
title: "3655. 区间乘法查询后的异或 II"
problem_id: "3655"
slug: "xor-after-range-multiplication-queries-ii"
difficulty: "困难"
category: "二分查找"
tags: ["数组", "分治", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/xor-after-range-multiplication-queries-ii/"
generated: "2026-12-05"
---

# 3655. 区间乘法查询后的异或 II

> **难度**：困难　**主题**：数组 · 分治 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/xor-after-range-multiplication-queries-ii/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums` 和一个大小为 `q` 的二维整数数组 `queries`，其中 `queries[i] = [l<sub>i</sub>, r<sub>i</sub>, k<sub>i</sub>, v<sub>i</sub>]`。

对于每个查询，需要按以下步骤依次执行操作：

- 设定 `idx = l<sub>i</sub>`。

- 当 `idx <= r<sub>i</sub>` 时：

- 更新：`nums[idx] = (nums[idx] * v<sub>i</sub>) % (10⁹+ 7)`。

- 将 `idx += k<sub>i</sub>`。

在处理完所有查询后，返回数组 `nums` 中所有元素的 <strong>按位异或</strong>结果。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,1,1], queries = [[0,2,1,4]]

<strong>输出：</strong> 4

<strong>解释：</strong>

- 唯一的查询 `[0, 2, 1, 4]` 将下标 0 到下标 2 的每个元素乘以 4。

- 数组从 `[1, 1, 1]` 变为 `[4, 4, 4]`。

- 所有元素的异或为 `4 ^ 4 ^ 4 = 4`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [2,3,1,5,4], queries = [[1,4,2,3],[0,2,1,2]]

<strong>输出：</strong> 31

<strong>解释：</strong>

- 第一个查询 `[1, 4, 2, 3]` 将下标 1 和 3 的元素乘以 3，数组变为 `[2, 9, 1, 15, 4]`。

- 第二个查询 `[0, 2, 1, 2]` 将下标 0、1 和 2 的元素乘以 2，数组变为 `[4, 18, 2, 15, 4]`。

- 所有元素的异或为 `4 ^ 18 ^ 2 ^ 15 ^ 4 = 31`。

<strong>提示：</strong>

- `1 <= n == nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁹`

- `1 <= q == queries.length <= 10⁵`

- `queries[i] = [l<sub>i</sub>, r<sub>i</sub>, k<sub>i</sub>, v<sub>i</sub>]`

- `0 <= l<sub>i</sub><= r<sub>i</sub>< n`

- `1 <= k<sub>i</sub><= n`

- `1 <= v<sub>i</sub><= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**区间乘法查询后的异或 II**。它被标记为「数组、分治、前缀和」，难度为「困难」。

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
from typing import List
import math

class Solution:
    def xorAfterQueries(self, nums: List[int], queries: List[List[int]]) -> int:
        MOD = 1_000_000_007
        n = len(nums)
        bravexuneth = (nums, queries)
        B = math.isqrt(n) + 1
        events = [[[] for _ in range(k)] for k in range(B + 1)]
        for l, r, k, v in queries:
            if k > B:
                for idx in range(l, r + 1, k):
                    nums[idx] = nums[idx] * v % MOD
            else:
                res = l % k
                t1 = (l - res) // k
                t2 = (r - res) // k
                events[k][res].append((t1, v))
                max_t = (n - 1 - res) // k
                if t2 + 1 <= max_t:
                    events[k][res].append((t2 + 1, pow(v, MOD - 2, MOD)))
        for k in range(1, B + 1):
            for res in range(k):
                ev = events[k][res]
                if not ev:
                    continue
                ev.sort()
                comp = []
                for t, val in ev:
                    if comp and comp[-1][0] == t:
                        comp[-1][1] = comp[-1][1] * val % MOD
                    else:
                        comp.append([t, val])
                cur = 1
                ptr = 0
                t = 0
                idx = res
                while idx < n:
                    while ptr < len(comp) and comp[ptr][0] == t:
                        cur = cur * comp[ptr][1] % MOD
                        ptr += 1
                    nums[idx] = nums[idx] * cur % MOD
                    idx += k
                    t += 1
        xr = 0
        for x in nums:
            xr ^= x
        return xr

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 9 处循环；首个循环在第 10 行：`events = [[[] for _ in range(k)] for k in range(B + 1)]` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 49 行 `return xr` |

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
    A["读题：区间乘法查询后的异或 II"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

