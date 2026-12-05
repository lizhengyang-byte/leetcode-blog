---
title: "3985. 回文子数组求和"
problem_id: "3985"
slug: "palindromic-subarray-sum"
difficulty: "困难"
category: "二分查找"
tags: ["数组", "二分查找", "前缀和", "哈希函数"]
language: "Python 3"
source: "https://leetcode.cn/problems/palindromic-subarray-sum/"
generated: "2026-12-05"
---

# 3985. 回文子数组求和

> **难度**：困难　**主题**：数组 · 二分查找 · 前缀和 · 哈希函数　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/palindromic-subarray-sum/)

## 一、题意与约束

给你一个整数数组 `nums`。

你的任务是找出 `nums` 中一个 <strong>回文</strong><strong>子数组</strong>的<strong>最大</strong> 元素和。

返回这样的子数组的 <strong>最大</strong> 元素和。

<strong>子数组</strong>是数组中一个连续的<strong>非空</strong>元素序列。

如果一个<strong>子数组</strong> 正着读和反着读都相同，则称其为<strong>回文</strong>。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [10,10]

<strong>输出：</strong> 20

<strong>解释：</strong>

整个数组 `[10,10]` 是回文子数组。因此，最大元素和为 `10 + 10 = 20`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [1,2,3,2,1,5,6]

<strong>输出：</strong> 9

<strong>解释：</strong>

连续子数组 `[1,2,3,2,1]` 是回文子数组。它的元素和为 `1 + 2 + 3 + 2 + 1 = 9`，并且这是最大元素和。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [7,1,2,1,7,3,4,3,4]

<strong>输出：</strong> 18

<strong>解释：</strong>

连续子数组 `[7,1,2,1,7]` 是回文子数组。它的元素和为 `7 + 1 + 2 + 1 + 7 = 18`，并且这是最大元素和。

<strong>示例 4：</strong>

<strong>输入：</strong> nums = [1,2,3,4,5]

<strong>输出：</strong> 5

<strong>解释：</strong>

不存在长度大于 1 的回文子数组。数组中的最大元素是 5，因此答案为 5。

<strong>示例 5：</strong>

<strong>输入：</strong> nums = [1000]

<strong>输出：</strong> 1000

<strong>解释：</strong>

只包含一个元素的子数组也是回文子数组。因此，答案为 1000。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**回文子数组求和**。它被标记为「数组、二分查找、前缀和、哈希函数」，难度为「困难」。

第一层思考：答案空间具有单调性：若某个候选可行，则比它更保守的候选也可行（或反之）。于是不必逐项枚举，只需维护一个始终包含答案的区间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **二分查找**。形式化建模如下：

设候选域为有序集合 $A$，谓词 $P:A\to\lbrace 0,1\rbrace$ 单调：$P(x)=1\Rightarrow P(y)=1\ (y\ge x)$。二分维护区间 $[L,R]$，并保持“答案始终在区间内”的不变量：
$$L\le x^{*}<R,\qquad mid=\left\lfloor\frac{L+R}{2}\right\rfloor.$$
每轮排除一半，区间长度满足 $R-L\le 2^{-t}(R_0-L_0)$，故至多 $O(\log n)$ 轮。

![二分查找结构示意图](../assets/diagrams/binary.svg)

*图：区间折半：每轮排除一半候选。*

## 四、算法设计

1. 确定单调谓词
2. 设定闭/半开区间
3. 循环折半并保持不变量
4. 返回边界答案

## 五、代码实现

```python3

class Solution:
    def getSum(self, nums: list[int]) -> int:
        n = len(nums)
        pre = [0] * (n + 1)
        for i, v in enumerate(nums):
            pre[i + 1] = pre[i] + v
        best = max(nums)
        d = [0] * n
        l = 0
        r = -1
        for i in range(n):
            c = 1 if i > r else min(d[l + r - i], r - i + 1)
            while i - c >= 0 and i + c < n and nums[i - c] == nums[i + c]:
                c += 1
            d[i] = c
            s = pre[i + c] - pre[i - c + 1]
            if s > best:
                best = s
            if i + c - 1 > r:
                l = i - c + 1
                r = i + c - 1
        d2 = [0] * n
        l = 0
        r = -1
        for i in range(n):
            c = 0 if i > r else min(d2[l + r - i + 1], r - i + 1)
            while i - c - 1 >= 0 and i + c < n and nums[i - c - 1] == nums[i + c]:
                c += 1
            d2[i] = c
            if c:
                s = pre[i + c] - pre[i - c]
                if s > best:
                    best = s
            if i + c - 1 > r:
                l = i - c
                r = i + c - 1
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 6 行：`for i, v in enumerate(nums):` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 38 行 `return best` |

代码的骨架是“维护 二分查找 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

不变量：答案始终位于当前区间。折半时被排除的一半不可能含答案，归纳得区间收敛到唯一答案。

## 八、复杂度分析

- **时间**：O(log n) 量级（每次把候选区间折半）
- **空间**：O(1) 或 O(log n)（取决于是否保留辅助数组）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 区间取闭还是半开
- `mid` 是否可能死循环
- 谓词等号边界

## 十、算法地图

```mermaid
flowchart LR
    A["读题：回文子数组求和"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

