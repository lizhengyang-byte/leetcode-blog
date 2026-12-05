---
title: "3670. 没有公共位的整数最大乘积"
problem_id: "3670"
slug: "maximum-product-of-two-integers-with-no-common-bits"
difficulty: "中等"
category: "动态规划"
tags: ["位运算", "数组", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-product-of-two-integers-with-no-common-bits/"
generated: "2026-12-05"
---

# 3670. 没有公共位的整数最大乘积

> **难度**：中等　**主题**：位运算 · 数组 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-product-of-two-integers-with-no-common-bits/)

## 一、题意与约束

给你一个整数数组 `nums`。

请你找到两个 <strong>不同</strong>的下标 `i` 和 `j`，使得 `nums[i] * nums[j]` 的 <strong>乘积最大化</strong>，并且 `nums[i]` 和 `nums[j]` 的二进制表示中没有任何公共的置位 (set bit)。

返回这样一对数的 <strong>最大</strong>可能乘积。如果不存在这样的数对，则返回 0。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [1,2,3,4,5,6,7]

<strong>输出：</strong>12

<strong>解释：</strong>

最佳数对为 3 (011) 和 4 (100)。它们没有公共的置位，并且 `3 * 4 = 12`。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [5,6,4]

<strong>输出:</strong> 0

<strong>解释：</strong>

每一对数字都有至少一个公共置位。因此，答案是 0。

<strong>示例 3：</strong>

<strong>输入：</strong>nums = [64,8,32]

<strong>输出：</strong>2048

<strong>解释：</strong>

没有任意一对数字共享公共置位，因此答案是两个最大元素的乘积：64 和 32 (`64 * 32 = 2048`)。

<strong>提示：</strong>

- `2 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁶`

## 二、思考过程

先抓住题目的对象与目标：**没有公共位的整数最大乘积**。它被标记为「位运算、数组、动态规划」，难度为「中等」。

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
    def maxProduct(self, nums: List[int]) -> int:
        try:
            import numpy as np
        except ImportError:
            return self._slow(nums)
        B = 20
        size = 1 << B
        arr = np.zeros(size, dtype=np.int32)
        for v in set(nums):
            arr[v] = v
        for b in range(B):
            step = 1 << b
            a = arr.reshape(-1, step << 1)
            a[:, step:] = np.maximum(a[:, step:], a[:, :step])
        full = size - 1
        best = 0
        for v in set(nums):
            u = int(arr[full ^ v])
            if u and (u & v) == 0:
                p = u * v
                if p > best:
                    best = p
        return best

    def _slow(self, nums):
        vals = sorted(set(nums), reverse=True)[:4000]
        best = 0
        for i in range(len(vals)):
            for j in range(i + 1, len(vals)):
                if vals[i] & vals[j] == 0:
                    p = vals[i] * vals[j]
                    if p > best:
                        best = p
                    break
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 11 行：`for v in set(nums):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 7 行 `return self._slow(nums)`；第 25 行 `return best` |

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
    A["读题：没有公共位的整数最大乘积"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

