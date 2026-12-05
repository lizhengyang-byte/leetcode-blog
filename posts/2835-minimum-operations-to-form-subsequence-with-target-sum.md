---
title: "2835. 使子序列的和等于目标的最少操作次数"
problem_id: "2835"
slug: "minimum-operations-to-form-subsequence-with-target-sum"
difficulty: "困难"
category: "数学"
tags: ["贪心", "位运算", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-operations-to-form-subsequence-with-target-sum/"
generated: "2026-12-05"
---

# 2835. 使子序列的和等于目标的最少操作次数

> **难度**：困难　**主题**：贪心 · 位运算 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-operations-to-form-subsequence-with-target-sum/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始的数组 `nums` ，它包含 <strong>非负</strong> 整数，且全部为 `2` 的幂，同时给你一个整数 `target` 。

一次操作中，你必须对数组做以下修改：

- 选择数组中一个元素 `nums[i]` ，满足 `nums[i] > 1` 。

- 将 `nums[i]` 从数组中删除。

- 在 `nums` 的 <strong>末尾</strong> 添加 <strong>两个</strong> 数，值都为 `nums[i] / 2` 。

你的目标是让 `nums` 的一个 <strong>子序列</strong> 的元素和等于 `target` ，请你返回达成这一目标的 <strong>最少操作次数</strong> 。如果无法得到这样的子序列，请你返回 `-1` 。

数组中一个 <strong>子序列</strong> 是通过删除原数组中一些元素，并且不改变剩余元素顺序得到的剩余数组。

<strong>示例 1：</strong>

```
输入：nums = [1,2,8], target = 7
输出：1
解释：第一次操作中，我们选择元素 nums[2] 。数组变为 nums = [1,2,4,4] 。
这时候，nums 包含子序列 [1,2,4] ，和为 7 。
无法通过更少的操作得到和为 7 的子序列。
```

<strong>示例 2：</strong>

```
输入：nums = [1,32,1,2], target = 12
输出：2
解释：第一次操作中，我们选择元素 nums[1] 。数组变为 nums = [1,1,2,16,16] 。
第二次操作中，我们选择元素 nums[3] 。数组变为 nums = [1,1,2,16,8,8] 。
这时候，nums 包含子序列 [1,1,2,8] ，和为 12 。
无法通过更少的操作得到和为 12 的子序列。
```

<strong>示例 3：</strong>

```
输入：nums = [1,32,1], target = 35
输出：-1
解释：无法得到和为 35 的子序列。
```

<strong>提示：</strong>

- `1 <= nums.length <= 1000`

- `1 <= nums[i] <= 2³⁰`

- `nums` 只包含非负整数，且均为 2 的幂。

- `1 <= target < 2³¹`

## 二、思考过程

先抓住题目的对象与目标：**使子序列的和等于目标的最少操作次数**。它被标记为「贪心、位运算、数组」，难度为「困难」。

第一层思考：先寻找不变量与封闭形式：模运算、最大公约数、组合计数或奇偶性往往能把模拟降为公式。计算时注意溢出、取模与边界。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **数学**。形式化建模如下：

若运算在模 $m$ 下进行，则利用同余关系
$$a\equiv b\pmod m\ \Rightarrow\ f(a)\equiv f(b)\pmod m.$$
快速幂把 $a^n$ 拆成二进制乘积，递归式 $a^n=(a^{n/2})^2$（偶）或 $a(a^{(n-1)/2})^2$（奇），深度 $O(\log n)$。

![数学结构示意图](../assets/diagrams/math.svg)

*图：公式化：同余、最大公约数与快速幂。*

## 四、算法设计

1. 化为公式或同余式
2. 预处理必要数表
3. 按公式计算
4. 处理溢出与边界

## 五、代码实现

```python3

class Solution:
    def minOperations(self, nums: List[int], target: int) -> int:
        if sum(nums) < target:
            return -1
        cnt = [0] * 32
        for v in nums:
            e = v.bit_length() - 1
            cnt[e] += 1
        ops = 0
        for i in range(31):
            if (target >> i) & 1:
                if cnt[i] > 0:
                    cnt[i] -= 1
                else:
                    j = i + 1
                    while j < 32 and cnt[j] == 0:
                        j += 1
                    if j >= 32:
                        return -1
                    ops += j - i
                    cnt[j] -= 1
                    for kk in range(i, j):
                        cnt[kk] += 1
                    cnt[i] -= 1
            cnt[i + 1] += cnt[i] // 2
        return ops

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 7 行：`for v in nums:` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 5 行 `return -1`；第 20 行 `return -1` |

代码的骨架是“维护 数学 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

按定义展开或对指数/规模归纳；模运算保持同余，快速幂每轮规模减半，故结果与复杂度均成立。

## 八、复杂度分析

- **时间**：O(log n)（快速幂/欧几里得）或 O(n)（线性筛/组合递推）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 整数溢出
- 负数取模
- 0 与 1 的边界

## 十、算法地图

```mermaid
flowchart LR
    A["读题：使子序列的和等于目标的最少操作次数"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

