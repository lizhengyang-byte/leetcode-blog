---
title: "2926. 平衡子序列的最大和"
problem_id: "2926"
slug: "maximum-balanced-subsequence-sum"
difficulty: "困难"
category: "动态规划"
tags: ["树状数组", "线段树", "数组", "二分查找", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-balanced-subsequence-sum/"
generated: "2026-12-05"
---

# 2926. 平衡子序列的最大和

> **难度**：困难　**主题**：树状数组 · 线段树 · 数组 · 二分查找 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-balanced-subsequence-sum/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始的整数数组 `nums` 。

`nums` 一个长度为 `k` 的 <strong>子序列</strong> 指的是选出 `k` 个 <strong>下标</strong> `i<sub>0</sub>< i<sub>1</sub>< ... < i<sub>k-1</sub>` ，如果这个子序列满足以下条件，我们说它是 <strong>平衡的</strong> ：

- 对于范围 `[1, k - 1]` 内的所有 `j` ，`nums[i<sub>j</sub>] - nums[i<sub>j-1</sub>] >= i<sub>j</sub>- i<sub>j-1</sub>` 都成立。

`nums` 长度为 `1` 的 <strong>子序列</strong> 是平衡的。

请你返回一个整数，表示 `nums` <strong>平衡</strong> 子序列里面的 <strong>最大元素和</strong> 。

一个数组的 <strong>子序列</strong> 指的是从原数组中删除一些元素（<strong>也可能一个元素也不删除</strong>）后，剩余元素保持相对顺序得到的 <strong>非空</strong> 新数组。

<strong>示例 1：</strong>

```
输入：nums = [3,3,5,6]
输出：14
解释：这个例子中，选择子序列 [3,5,6] ，下标为 0 ，2 和 3 的元素被选中。
nums[2] - nums[0] >= 2 - 0 。
nums[3] - nums[2] >= 3 - 2 。
所以，这是一个平衡子序列，且它的和是所有平衡子序列里最大的。
包含下标 1 ，2 和 3 的子序列也是一个平衡的子序列。
最大平衡子序列和为 14 。
```

<strong>示例 2：</strong>

```
输入：nums = [5,-1,-3,8]
输出：13
解释：这个例子中，选择子序列 [5,8] ，下标为 0 和 3 的元素被选中。
nums[3] - nums[0] >= 3 - 0 。
所以，这是一个平衡子序列，且它的和是所有平衡子序列里最大的。
最大平衡子序列和为 13 。
```

<strong>示例 3：</strong>

```
输入：nums = [-2,-1]
输出：-1
解释：这个例子中，选择子序列 [-1] 。
这是一个平衡子序列，而且它的和是 nums 所有平衡子序列里最大的。
```

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `-10⁹<= nums[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**平衡子序列的最大和**。它被标记为「树状数组、线段树、数组、二分查找」，难度为「困难」。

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
    def maxBalancedSubsequenceSum(self, nums: List[int]) -> int:
        n = len(nums)
        keys = sorted(set(nums[i] - i for i in range(n)))
        m = len(keys)
        import bisect
        NEG = float('-inf')
        bit = [NEG] * (m + 2)
        ans = NEG
        for i in range(n):
            key = nums[i] - i
            idx = bisect.bisect_left(keys, key) + 1
            best = NEG
            j = idx
            while j > 0:
                if bit[j] > best:
                    best = bit[j]
                j -= j & (-j)
            cur = nums[i] + (best if best > 0 else 0)
            ans = max(ans, cur)
            j = idx
            while j <= m:
                if cur > bit[j]:
                    bit[j] = cur
                j += j & (-j)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 5 行：`keys = sorted(set(nums[i] - i for i in range(n)))` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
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
    A["读题：平衡子序列的最大和"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

