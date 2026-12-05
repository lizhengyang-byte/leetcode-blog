---
title: "689. 三个无重叠子数组的最大和"
problem_id: "689"
slug: "maximum-sum-of-3-non-overlapping-subarrays"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "动态规划", "前缀和", "滑动窗口"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-sum-of-3-non-overlapping-subarrays/"
generated: "2026-12-05"
---

# 689. 三个无重叠子数组的最大和

> **难度**：困难　**主题**：数组 · 动态规划 · 前缀和 · 滑动窗口　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-sum-of-3-non-overlapping-subarrays/)

## 一、题意与约束

给你一个整数数组 `nums` 和一个整数 `k` ，找出三个长度为 `k` 、互不重叠、且全部数字和最大的子数组，并返回这三个子数组。

以下标的数组形式返回结果，数组中的每一项分别指示每个子数组的起始位置（下标从 <strong>0</strong> 开始）。如果有多个结果，返回字典序最小的一个。

<strong>示例 1：</strong>

```
输入：nums = [1,2,1,2,6,7,5,1], k = 2
输出：[0,3,5]
解释：子数组 [1, 2], [2, 6], [7, 5] 对应的起始下标为 [0, 3, 5]。
也可以取 [2, 1], 但是结果 [1, 3, 5] 在字典序上更大。
```

<strong>示例 2：</strong>

```
输入：nums = [1,2,1,2,1,2,1,2,1], k = 2
输出：[0,2,4]
```

<strong>提示：</strong>

- `1 <= nums.length <= 2 * 10⁴`

- `1 <= nums[i] < 2¹⁶`

- `1 <= k <= floor(nums.length / 3)`

## 二、思考过程

先抓住题目的对象与目标：**三个无重叠子数组的最大和**。它被标记为「数组、动态规划、前缀和、滑动窗口」，难度为「困难」。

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
    def maxSumOfThreeSubarrays(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        s = [0]*(n+1)
        for i, x in enumerate(nums):
            s[i+1] = s[i] + x
        w = [s[i+k]-s[i] for i in range(n-k+1)]
        m = len(w)
        best1 = [0]*m
        idx = 0
        for i in range(m):
            if w[i] > w[idx]:
                idx = i
            best1[i] = idx
        best2 = [None]*m
        idx2 = -1
        for i in range(k, m):
            if idx2 < 0 or w[i] + w[best1[i-k]] > w[idx2] + w[best1[idx2-k]]:
                idx2 = i
            best2[i] = idx2
        best = None
        for i in range(2*k, m):
            j = best2[i-k]
            if j is None:
                continue
            ii = best1[j-k]
            cand = [ii, j, i]
            if best is None or sum(w[t] for t in cand) > sum(w[t] for t in best):
                best = cand
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 5 行：`for i, x in enumerate(nums):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 30 行 `return best` |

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
    A["读题：三个无重叠子数组的最大和"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

