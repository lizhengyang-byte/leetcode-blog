---
title: "2644. 找出可整除性得分最大的整数"
problem_id: "2644"
slug: "find-the-maximum-divisibility-score"
difficulty: "简单"
category: "数组与序列"
tags: ["数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-the-maximum-divisibility-score/"
generated: "2026-12-05"
---

# 2644. 找出可整除性得分最大的整数

> **难度**：简单　**主题**：数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-the-maximum-divisibility-score/)

## 一、题意与约束

给你两个整数数组 `nums` 和 `divisors` 。

`divisors[i]` 的 <strong>可整除性得分</strong> 等于满足 `nums[j]` 能被 `divisors[i]` 整除的下标 `j` 的数量。

返回 <strong>可整除性得分</strong> 最大的整数 `divisors[i]` 。如果有多个整数具有最大得分，则返回数值最小的一个。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [2,9,15,50], divisors = [5,3,7,2]

<strong>输出：</strong>2

<strong>解释：</strong>

`divisors[0]` 的可整除性分数为 2 因为 `nums[2]` 和 `nums[3]` 能被 5 整除。

`divisors[1]` 的可整除性分数为 2 因为 `nums[1]` 和 `nums[2]` 能被 3 整除。

`divisors[2]` 的可整除性分数为 0 因为 `nums` 中没有数字能被 7 整除。

`divisors[3]` 的可整除性分数为 2 因为 `nums[0]` 和 `nums[3]` 能够被 2 整除。

因为 `divisors[0]` 、`divisor[1]` 和 `divisors[3]` 有相同的可整除性分数，我们返回更小的那个 `divisors[3]`。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [4,7,9,3,9], divisors = [5,2,3]

<strong>输出：</strong>3

<strong>解释：</strong>

`divisors[0]` 的可整除性分数为 0 因为 `nums` 中没有数字能被 5 整除。

`divisors[1]` 的可整除性分数为 1 因为只有 `nums[0]` 能被 2 整除。

`divisors[2]` 的可整除性分数为 3 因为 `nums[2]` ，`nums[3]` 和 `nums[4]` 能被 3 整除。

<strong>示例 3：</strong>

<strong>输入：</strong>nums = [20,14,21,10], divisors = [10,16,20]

<strong>输出：</strong>10

<strong>解释：</strong>

`divisors[0]` 的可整除性分数为 2 因为 `nums[0]` 和 `nums[3]` 能被 10 整除。

`divisors[1]` 的可整除性分数为 0 因为 `nums` 中没有数字能被 16 整除。

`divisors[2]` 的可整除性分数为 1 因为 `nums[0]` 能被 20 整除。

因为 `divisors[0]` 的可整除性分数最大，我们返回 `divisors[0]`。

<strong>提示：</strong>

- `1 <= nums.length, divisors.length <= 1000`

- `1 <= nums[i], divisors[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**找出可整除性得分最大的整数**。它被标记为「数组」，难度为「简单」。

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
    def maxDivScore(self, nums, divisors):
        best_score = -1
        best_div = 10**18
        for d in divisors:
            score = sum(1 for v in nums if v % d == 0)
            if score > best_score or (score == best_score and d < best_div):
                best_score = score
                best_div = d
        return best_div

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 5 行：`for d in divisors:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 10 行 `return best_div` |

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
    A["读题：找出可整除性得分最大的整数"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

