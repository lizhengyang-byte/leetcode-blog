---
title: "3976. 乘以系数后最大子数组和"
problem_id: "3976"
slug: "maximum-subarray-sum-after-multiplier"
difficulty: "中等"
category: "动态规划"
tags: ["数组", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-subarray-sum-after-multiplier/"
generated: "2026-12-05"
---

# 3976. 乘以系数后最大子数组和

> **难度**：中等　**主题**：数组 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-subarray-sum-after-multiplier/)

## 一、题意与约束

给你一个整数数组 `nums` 和一个正整数 `k`。

你必须选择 `nums` 的一个 <strong>子数组</strong> 并执行以下操作之一：

- 将所选子数组中的每个数字乘以 `k`。

- 将所选子数组中的每个数字除以 `k`。

- 当正数除以 `k` 时，除法结果 <strong>向下取整</strong>。

- 当负数除以 `k` 时，除法结果 <strong>向上取整</strong>。

返回结果数组中 <strong>非空</strong> 子数组的 <strong>最大</strong> 可能和。

注意，用于执行操作的 <strong>子数组</strong> 与用于求和的 <strong>子数组</strong> 可以是 <strong>不同</strong> 的。

<strong>子数组</strong> 是数组中一段连续的 <strong>非空</strong> 元素序列。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,-2,3,4,-5], k = 2

<strong>输出：</strong> 14

<strong>解释：</strong>

- 将子数组 `[3, 4]` 中的每个数字乘以 2。

- 结果为 `nums = [1, -2, 6, 8, -5]`。

- 和最大的子数组是 `[6, 8]`，因此输出为 `6 + 8 = 14`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [-5,-4,-3], k = 2

<strong>输出：</strong> -1

<strong>解释：</strong>

- 将子数组 `[-3]` 中的每个数字除以 2。

- 结果为 `nums = [-5, -4, -1]`。

- 和最大的子数组是 `[-1]`，因此输出为 -1。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `-10⁵<= nums[i] <= 10⁵`

- `1 <= k <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**乘以系数后最大子数组和**。它被标记为「数组、动态规划」，难度为「中等」。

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
    def maxSubarraySum(self, nums: List[int], k: int) -> int:
        NEG = float('-inf')
        a0 = NEG
        cin_m = NEG
        cin_d = NEG
        caf_m = NEG
        caf_d = NEG
        ans = NEG
        for x in nums:
            tm = x * k
            if x >= 0:
                td = x // k
            else:
                td = -((-x) // k)
            n0 = x if a0 == NEG else max(x, a0 + x)
            nm = max(tm, (a0 if a0 != NEG else NEG) + tm, (cin_m if cin_m != NEG else NEG) + tm)
            nd = max(td, (a0 if a0 != NEG else NEG) + td, (cin_d if cin_d != NEG else NEG) + td)

            fam = max((cin_m if cin_m != NEG else NEG) + x, (caf_m if caf_m != NEG else NEG) + x)
            fad = max((cin_d if cin_d != NEG else NEG) + x, (caf_d if caf_d != NEG else NEG) + x)
            a0, cin_m, cin_d, caf_m, caf_d = n0, nm, nd, fam, fad
            for v in (a0, cin_m, cin_d, caf_m, caf_d):
                if v > ans:
                    ans = v
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 11 行：`for x in nums:` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 27 行 `return ans` |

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
    A["读题：乘以系数后最大子数组和"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

