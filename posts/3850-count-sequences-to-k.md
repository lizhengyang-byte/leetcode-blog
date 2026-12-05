---
title: "3850. 统计结果等于 K 的序列数目"
problem_id: "3850"
slug: "count-sequences-to-k"
difficulty: "困难"
category: "动态规划"
tags: ["记忆化", "数组", "数学", "动态规划", "数论"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-sequences-to-k/"
generated: "2026-12-05"
---

# 3850. 统计结果等于 K 的序列数目

> **难度**：困难　**主题**：记忆化 · 数组 · 数学 · 动态规划 · 数论　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-sequences-to-k/)

## 一、题意与约束

给你一个整数数组 `nums` 和一个整数 `k`。

从初始值 `val = 1` 开始，从左到右处理 `nums`。在每个下标 `i` 处，你必须 <strong>恰好选择</strong> 以下操作之一：

- 将 `val` 乘以 `nums[i]`。

- 将 `val` 除以 `nums[i]`。

- 保持 `val` 不变。

在处理完所有元素后，当且仅当 `val` 的最终有理数值 <strong>恰好</strong> 等于 `k` 时，才认为 `val` <strong>等于</strong> `k`。

返回生成 `val == k` 的 <strong>不同</strong> 选择序列的数量。

<strong>注意：</strong>除法是有理数除法（精确除法），而不是整数除法。例如，`2 / 4 = 1 / 2`。

<strong>示例 1:</strong>

<strong>输入:</strong> nums = [2,3,2], k = 6

<strong>输出:</strong> 2

<strong>解释:</strong>

以下 2 个不同的选择序列导致 `val == k`：

| 序列 | 对 nums[0] 的操作 | 对 nums[1] 的操作 | 对 nums[2] 的操作 | 最终 val |
| --- | --- | --- | --- | --- |
| 1 | 乘法： val = 1 * 2 = 2 | 乘法： val = 2 * 3 = 6 | 保持 val 不变 | 6 |
| 2 | 保持 val 不变 | 乘法： val = 1 * 3 = 3 | 乘法： val = 3 * 2 = 6 | 6 |

<strong>示例 2:</strong>

<strong>输入:</strong> nums = [4,6,3], k = 2

<strong>输出:</strong> 2

<strong>解释:</strong>

以下 2 个不同的选择序列导致 `val == k`：

| 序列 | 对 nums[0] 的操作 | 对 nums[1] 的操作 | 对 nums[2] 的操作 | 最终 val |
| --- | --- | --- | --- | --- |
| 1 | 乘法： val = 1 * 4 = 4 | 除法： val = 4 / 6 = 2 / 3 | 乘法： val = (2 / 3) * 3 = 2 | 2 |
| 2 | 保持 val 不变 | 乘法： val = 1 * 6 = 6 | 除法： val = 6 / 3 = 2 | 2 |

<strong>示例 3:</strong>

<strong>输入:</strong> nums = [1,5], k = 1

<strong>输出:</strong> 3

<strong>解释:</strong>

以下 3 个不同的选择序列导致 `val == k`：

| 序列 | 对 nums[0] 的操作 | 对 nums[1] 的操作 | 最终 val |
| --- | --- | --- | --- |
| 1 | 乘法： val = 1 * 1 = 1 | 保持 val 不变 | 1 |
| 2 | 除法： val = 1 / 1 = 1 | 保持 val 不变 | 1 |
| 3 | 保持 val 不变 | 保持 val 不变 | 1 |

<strong>提示:</strong>

- `1 <= nums.length <= 19`

- `1 <= nums[i] <= 6`

- `1 <= k <= 10¹⁵`

## 二、思考过程

先抓住题目的对象与目标：**统计结果等于 K 的序列数目**。它被标记为「记忆化、数组、数学、动态规划」，难度为「困难」。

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
    def countSequences(self, nums: list[int], k: int) -> int:
        from itertools import product
        pr = (2, 3, 5)
        e = [0, 0, 0]
        x = k
        for i, p in enumerate(pr):
            while x % p == 0:
                x //= p
                e[i] += 1
        if x != 1:
            return 0
        vecs = []
        for v in nums:
            r = [0, 0, 0]
            for i, p in enumerate(pr):
                while v % p == 0:
                    v //= p
                    r[i] += 1
            if v != 1:
                return 0
            vecs.append(r)
        def enum(part):
            d = {}
            n = len(part)
            for signs in product((1, 0, -1), repeat=n):
                s0 = s1 = s2 = 0
                for si, v in zip(signs, part):
                    s0 += si * v[0]
                    s1 += si * v[1]
                    s2 += si * v[2]
                t = (s0, s1, s2)
                d[t] = d.get(t, 0) + 1
            return d
        h = len(nums) // 2
        L = enum(vecs[:h])
        R = enum(vecs[h:])
        ans = 0
        for t, c in R.items():
            ans += c * L.get((e[0] - t[0], e[1] - t[1], e[2] - t[2]), 0)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 8 行：`for i, p in enumerate(pr):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 13 行 `return 0`；第 22 行 `return 0` |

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
    A["读题：统计结果等于 K 的序列数目"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

