---
title: "3757. 有效子序列的数量"
problem_id: "3757"
slug: "number-of-effective-subsequences"
difficulty: "困难"
category: "动态规划"
tags: ["位运算", "数组", "数学", "动态规划", "组合数学"]
language: "Python 3"
source: "https://leetcode.cn/problems/number-of-effective-subsequences/"
generated: "2026-12-05"
---

# 3757. 有效子序列的数量

> **难度**：困难　**主题**：位运算 · 数组 · 数学 · 动态规划 · 组合数学　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/number-of-effective-subsequences/)

## 一、题意与约束

给你一个整数数组 `nums`。

数组的 <strong>强度</strong>定义为数组中所有元素的 <strong>按位或 (Bitwise OR)</strong>。

如果移除某个 <strong>子序列</strong>会使剩余数组的 <strong>强度严格减少</strong>，那么该子序列被称为 <strong>有效子序列</strong>。

返回数组中 <strong>有效子序列</strong>的数量。由于答案可能很大，请返回结果对 `10⁹+ 7` 取模后的值。

<strong>子序列</strong>是一个 <strong>非空</strong>数组，它是由另一个数组删除一些（或不删除任何）元素，并且不改变剩余元素的相对顺序得到的。

空数组的按位或为 0。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,2,3]

<strong>输出：</strong> 3

<strong>解释：</strong>

- 数组的按位或为 `1 OR 2 OR 3 = 3`。

- 有效子序列为：

- `[1, 3]`：剩余元素 `[2]` 的按位或为 2。

- `[2, 3]`：剩余元素 `[1]` 的按位或为 1。

- `[1, 2, 3]`：剩余元素 `[]` 的按位或为 0。

- 因此，有效子序列的总数为 3。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [7,4,6]

<strong>输出：</strong> 4

<strong>解释：</strong>

- 数组的按位或为 `7 OR 4 OR 6 = 7`。

- 有效子序列为：

- `[7]`：剩余元素 `[4, 6]` 的按位或为 6。

- `[7, 4]`：剩余元素 `[6]` 的按位或为 6。

- `[7, 6]`：剩余元素 `[4]` 的按位或为 4。

- `[7, 4, 6]`：剩余元素 `[]` 的按位或为 0。

- 因此，有效子序列的总数为 4。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [8,8]

<strong>输出：</strong> 1

<strong>解释：</strong>

- 数组的按位或为 `8 OR 8 = 8`。

- 只有子序列 `[8, 8]` 是有效的，因为移除它会使剩余数组为空，按位或为 0。

- 因此，有效子序列的总数为 1。

<strong>示例 4：</strong>

<strong>输入：</strong> nums = [2,2,1]

<strong>输出：</strong> 5

<strong>解释：</strong>

- 数组的按位或为 `2 OR 2 OR 1 = 3`。

- 有效子序列为：

- `[1]`：剩余元素 `[2, 2]` 的按位或为 2。

- `[2, 1]`（包括 `nums[0]` 和 `nums[2]`）：剩余元素 `[2]` 的按位或为 2。

- `[2, 1]`（包括 `nums[1]` 和 `nums[2]`）：剩余元素 `[2]` 的按位或为 2。

- `[2, 2]`：剩余元素 `[1]` 的按位或为 1。

- `[2, 2, 1]`：剩余元素 `[]` 的按位或为 0。

- 因此，有效子序列的总数为 5。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁶`

## 二、思考过程

先抓住题目的对象与目标：**有效子序列的数量**。它被标记为「位运算、数组、数学、动态规划」，难度为「困难」。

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
    def countEffective(self, nums: List[int]) -> int:
        MOD = 10**9 + 7
        total = 0
        for v in nums:
            total |= v
        bits = [b for b in range(20) if (total >> b) & 1]
        B = len(bits)
        size = 1 << B
        bitpos = {b: i for i, b in enumerate(bits)}

        freq = [0] * size
        for v in nums:
            vm = 0
            t = v & total
            while t:
                lb = t & -t
                b = lb.bit_length() - 1
                vm |= 1 << bitpos[b]
                t -= lb
            freq[vm] += 1

        # subset zeta: freq[mask] = number of elements whose used-bit mask is a subset of mask
        for i in range(B):
            step = 1 << i
            jump = step << 1
            for base in range(0, size, jump):
                for j in range(base + step, base + jump):
                    freq[j] += freq[j - step]

        pow2 = [1] * (len(nums) + 1)
        for i in range(1, len(nums) + 1):
            pow2[i] = pow2[i - 1] * 2 % MOD

        full = size - 1
        ans = 0
        for mask in range(1, size):
            avoid = freq[full ^ mask]
            term = pow2[avoid]
            if mask.bit_count() & 1:
                ans += term
            else:
                ans -= term
        return ans % MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 10 处循环；首个循环在第 7 行：`for v in nums:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 46 行 `return ans % MOD` |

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
    A["读题：有效子序列的数量"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

