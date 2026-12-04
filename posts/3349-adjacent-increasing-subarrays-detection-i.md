---
title: "3349. 检测相邻递增子数组 I"
problem_id: "3349"
slug: "adjacent-increasing-subarrays-detection-i"
difficulty: "简单"
category: "数组与序列"
tags: ["数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/adjacent-increasing-subarrays-detection-i/"
generated: "2026-12-04"
---

# 3349. 检测相邻递增子数组 I

> **难度**：简单　**主题**：数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/adjacent-increasing-subarrays-detection-i/)

## 一、题意与约束

给你一个由 `n` 个整数组成的数组 `nums` 和一个整数 `k`，请你确定是否存在 <strong>两个</strong> <strong>相邻</strong> 且长度为 `k` 的 <strong>严格递增</strong> 子数组。具体来说，需要检查是否存在从下标 `a` 和 `b` (`a < b`) 开始的 <strong>两个</strong> 子数组，并满足下述全部条件：

- 这两个子数组 `nums[a..a + k - 1]` 和 `nums[b..b + k - 1]` 都是 <strong>严格递增</strong> 的。

- 这两个子数组必须是 <strong>相邻的</strong>，即 `b = a + k`。

如果可以找到这样的 <strong>两个</strong> 子数组，请返回 `true`；否则返回 `false`。

<strong>子数组</strong> 是数组中的一个连续<strong>非空</strong> 的元素序列。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [2,5,7,8,9,2,3,4,3,1], k = 3

<strong>输出：</strong>true

<strong>解释：</strong>

- 从下标 `2` 开始的子数组为 `[7, 8, 9]`，它是严格递增的。

- 从下标 `5` 开始的子数组为 `[2, 3, 4]`，它也是严格递增的。

- 两个子数组是相邻的，因此结果为 `true`。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [1,2,3,4,4,4,4,5,6,7], k = 5

<strong>输出：</strong>false

<strong>提示：</strong>

- `2 <= nums.length <= 100`

- `1 <= 2 * k <= nums.length`

- `-1000 <= nums[i] <= 1000`

## 二、思考过程

先抓住题目的对象与目标：**检测相邻递增子数组 I**。它被标记为「数组」，难度为「简单」。

第一层思考：数组问题的第一抓手是下标与区间。先明确要维护的是前缀、后缀、窗口还是差分，再决定扫描方向。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **数组与序列**。形式化建模如下：

数组 $a_0,\ldots,a_{n-1}$ 的前缀和定义为
$$S_i=\sum_{j<i}a_j,\qquad \sum_{j=l}^{r-1}a_j=S_r-S_l.$$
差分是其逆运算：区间加 $x$ 只需修改 $d_l+=x,\ d_r-=x$，最后前缀还原。

![数组与序列结构示意图](../assets/diagrams/array.svg)

*图：前缀和：区间和化为两个前缀之差。*

## 四、算法设计

1. 确定扫描方向
2. 维护前缀/差分/窗口
3. 逐元素更新
4. 输出区间结果

## 五、代码实现

```python3
class Solution:
    def hasIncreasingSubarrays(self, nums: List[int], k: int) -> bool:
        n = len(nums)
        for a in range(n - 2 * k + 1):
            ok = True
            for i in range(a, a + k - 1):
                if nums[i] >= nums[i + 1]:
                    ok = False
                    break
            if not ok:
                continue
            for i in range(a + k, a + 2 * k - 1):
                if nums[i] >= nums[i + 1]:
                    ok = False
                    break
            if ok:
                return True
        return False

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 4 行：`for a in range(n - 2 * k + 1):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 17 行 `return True`；第 18 行 `return False` |

代码的骨架是“维护 数组与序列 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

前缀和归纳：$S_{i+1}=S_i+a_i$，故任意区间和可由两个前缀相减得到；差分与前缀互为逆运算。

## 八、复杂度分析

- **时间**：O(n)（线性扫描）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空数组
- 单元素
- 下标越界与负数下标

## 十、算法地图

```mermaid
flowchart LR
    A["读题：检测相邻递增子数组 I"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

