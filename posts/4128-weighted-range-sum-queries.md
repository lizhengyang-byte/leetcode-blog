---
title: "4128. 查询子数组加权和"
problem_id: "4128"
slug: "weighted-range-sum-queries"
difficulty: "困难"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/weighted-range-sum-queries/"
generated: "2026-12-05"
---

# 4128. 查询子数组加权和

> **难度**：困难　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/weighted-range-sum-queries/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums` 和一个二维整数数组 `queries`。

按顺序处理这些查询：

- `[1, idx<sub>i</sub>, val<sub>i</sub>]`：将 `nums[idx<sub>i</sub>]` 设置为 `val<sub>i</sub>`。

- `[2, l<sub>i</sub>, r<sub>i</sub>]`：计算从 `l<sub>i</sub>` 到 `r<sub>i</sub>`（闭区间）的 <strong>子数组</strong>的 <strong>加权和</strong>：

`nums[l<sub>i</sub>] + 2 * nums[l<sub>i</sub>+ 1] + ... + (r<sub>i</sub>- l<sub>i</sub>+ 1) * nums[r<sub>i</sub>]`。

返回一个整数数组，按顺序包含所有类型 2 查询的结果。

<strong>子数组</strong>是数组中连续的 <strong>非空</strong>元素序列。

<strong>示例 1:</strong>

<strong>输入:</strong> nums = [1,2,3,4,5], queries = [[2,0,2],[1,2,6],[2,1,3],[2,3,4]]

<strong>输出:</strong> [14,26,14]

<strong>解释:</strong>

| i | queries[i] | 操作 | nums | 结果 |
| --- | --- | --- | --- | --- |
| 0 | [2, 0, 2] | 1*1 + 2*2 + 3*3 = 14 | [1, 2, 3, 4, 5] | 14 |
| 1 | [1, 2, 6] | 更新 nums[2] = 6 | [1, 2, 6, 4, 5] | - |
| 2 | [2, 1, 3] | 1*2 + 2*6 + 3*4 = 26 | [1, 2, 6, 4, 5] | 26 |
| 3 | [2, 3, 4] | 1*4 + 2*5 = 14 | [1, 2, 6, 4, 5] | 14 |

因此，`answer = [14, 26, 14]`。

<strong>示例 2:</strong>

<strong>输入:</strong> nums = [10,20], queries = [[1,0,5],[1,1,15]]

<strong>输出:</strong> []

<strong>解释:</strong>

| i | queries[i] | 操作 | nums | 结果 |
| --- | --- | --- | --- | --- |
| 0 | [1, 0, 5] | 更新 nums[0] = 5 | [5, 20] | - |
| 1 | [1, 1, 15] | 更新 nums[1] = 15 | [5, 15] | - |

因此，`answer = []`。

<strong>示例 3:</strong>

<strong>输入:</strong> nums = [2,3,3,6], queries = [[2,0,3],[2,3,3],[1,3,4],[2,0,3],[2,1,3]]

<strong>输出:</strong> [41,6,33,21]

<strong>解释:</strong>

| i | queries[i] | 操作 | nums | 结果 |
| --- | --- | --- | --- | --- |
| 0 | [2, 0, 3] | 1*2 + 2*3 + 3*3 + 4*6 = 41 | [2, 3, 3, 6] | 41 |
| 1 | [2, 3, 3] | 1*6 = 6 | [2, 3, 3, 6] | 6 |
| 2 | [1, 3, 4] | 更新 nums[3] = 4 | [2, 3, 3, 4] | - |
| 3 | [2, 0, 3] | 1*2 + 2*3 + 3*3 + 4*4 = 33 | [2, 3, 3, 4] | 33 |
| 4 | [2, 1, 3] | 1*3 + 2*3 + 3*4 = 21 | [2, 3, 3, 4] | 21 |

因此，`answer = [41, 6, 33, 21]`。

<strong>提示:</strong>

- `1 <= n == nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁵`

- `1 <= queries.length <= 10⁵`

- `queries[i] = [1, idx<sub>i</sub>, val<sub>i</sub>]` 或 `queries[i] = [2, l<sub>i</sub>, r<sub>i</sub>]`

- `0 <= idx<sub>i</sub><= n - 1`

- `1 <= val<sub>i</sub><= 10⁵`

- `0 <= l<sub>i</sub><= r<sub>i</sub><= n - 1`

## 二、思考过程

先抓住题目的对象与目标：**查询子数组加权和**。它被标记为「基础算法」，难度为「困难」。

第一层思考：先把输入、输出与约束形式化，再寻找可复用的子结构；用不变量约束每一步，最后检查边界与复杂度。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **综合算法**。形式化建模如下：

将问题抽象为状态空间 $(X,\to)$，解是一条从初始状态到目标状态的路径。若状态数为 $N$、平均分支为 $b$，朴素搜索代价约为 $O(b^d)$；利用记忆化或单调性可把已计算状态折叠为 $O(N)$。

![综合算法结构示意图](../assets/diagrams/general.svg)

*图：四步框架：形式化、建模、求解、验证。*

## 四、算法设计

1. 形式化输入输出
2. 选择状态表示
3. 迭代或递归求解
4. 验证边界

## 五、代码实现

```python3

class Solution:
    def rangeWeightedSum(self, nums, queries):
        n = len(nums)
        bit1 = [0] * (n + 1)
        bit2 = [0] * (n + 1)

        def add(bit, i, delta):
            i += 1
            while i <= n:
                bit[i] += delta
                i += i & -i

        def pref(bit, i):
            s = 0
            i += 1
            while i > 0:
                s += bit[i]
                i -= i & -i
            return s

        def rng(bit, l, r):
            return pref(bit, r) - (pref(bit, l - 1) if l > 0 else 0)

        a = nums[:]
        for i, x in enumerate(a):
            add(bit1, i, x)
            add(bit2, i, i * x)

        ans = []
        for q in queries:
            if q[0] == 1:
                _, idx, val = q
                d = val - a[idx]
                if d:
                    add(bit1, idx, d)
                    add(bit2, idx, idx * d)
                    a[idx] = val
            else:
                _, l, r = q
                s1 = rng(bit1, l, r)
                s2 = rng(bit2, l, r)
                ans.append(s2 - (l - 1) * s1)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 10 行：`while i <= n:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 20 行 `return s`；第 23 行 `return pref(bit, r) - (pref(bit, l - 1) if l > 0 else 0)` |

代码的骨架是“维护 综合算法 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对状态数或递归深度归纳：初始状态正确；每次转移只依赖已证明正确的状态，终止时得到目标解。

## 八、复杂度分析

- **时间**：O(n)（线性扫描）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 输入为空
- 答案不存在
- 极端数据规模

## 十、算法地图

```mermaid
flowchart LR
    A["读题：查询子数组加权和"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

