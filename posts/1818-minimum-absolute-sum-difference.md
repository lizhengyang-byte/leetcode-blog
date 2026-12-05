---
title: "1818. 绝对差值和"
problem_id: "1818"
slug: "minimum-absolute-sum-difference"
difficulty: "中等"
category: "二分查找"
tags: ["数组", "二分查找", "有序集合", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-absolute-sum-difference/"
generated: "2026-12-05"
---

# 1818. 绝对差值和

> **难度**：中等　**主题**：数组 · 二分查找 · 有序集合 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-absolute-sum-difference/)

## 一、题意与约束

给你两个正整数数组 `nums1` 和 `nums2` ，数组的长度都是 `n` 。

数组 `nums1` 和 `nums2` 的 <strong>绝对差值和</strong> 定义为所有 `|nums1[i] - nums2[i]|`（`0 <= i < n`）的 <strong>总和</strong>（<strong>下标从 0 开始</strong>）。

你可以选用 `nums1` 中的 <strong>任意一个</strong> 元素来替换 `nums1` 中的 <strong>至多</strong> 一个元素，以 <strong>最小化</strong> 绝对差值和。

在替换数组 `nums1` 中最多一个元素 <strong>之后</strong> ，返回最小绝对差值和。因为答案可能很大，所以需要对 `10⁹+ 7` <strong>取余</strong>后返回。

`|x|` 定义为：

- 如果 `x >= 0` ，值为 `x` ，或者

- 如果 `x <= 0` ，值为 `-x`

<strong>示例 1：</strong>

```
输入：nums1 = [1,7,5], nums2 = [2,3,5]
输出：3
解释：有两种可能的最优方案：
- 将第二个元素替换为第一个元素：[1,7,5] => [1,1,5] ，或者
- 将第二个元素替换为第三个元素：[1,7,5] => [1,5,5]
两种方案的绝对差值和都是 |1-2| + (|1-3| 或者 |5-3|) + |5-5| = 3
```

<strong>示例 2：</strong>

```
输入：nums1 = [2,4,6,8,10], nums2 = [2,4,6,8,10]
输出：0
解释：nums1 和 nums2 相等，所以不用替换元素。绝对差值和为 0
```

<strong>示例 3</strong><strong>：</strong>

```
输入：nums1 = [1,10,4,4,2,7], nums2 = [9,3,5,1,7,4]
输出：20
解释：将第一个元素替换为第二个元素：[1,10,4,4,2,7] => [10,10,4,4,2,7]
绝对差值和为 |10-9| + |10-3| + |4-5| + |4-1| + |2-7| + |7-4| = 20
```

<strong>提示：</strong>

- `n == nums1.length`

- `n == nums2.length`

- `1 <= n <= 10⁵`

- `1 <= nums1[i], nums2[i] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**绝对差值和**。它被标记为「数组、二分查找、有序集合、排序」，难度为「中等」。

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
    def minAbsoluteSumDiff(self, nums1, nums2):
        import bisect
        MOD = 10**9 + 7
        n = len(nums1)
        total = 0
        for a, b in zip(nums1, nums2):
            total += abs(a - b)
        arr = sorted(nums1)
        best_gain = 0
        for a, b in zip(nums1, nums2):
            d = abs(a - b)
            pos = bisect.bisect_left(arr, b)
            for cand in (pos - 1, pos, pos + 1):
                if 0 <= cand < n:
                    nd = abs(arr[cand] - b)
                    gain = d - nd
                    if gain > best_gain:
                        best_gain = gain
        return (total - best_gain) % MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 7 行：`for a, b in zip(nums1, nums2):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 20 行 `return (total - best_gain) % MOD` |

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
    A["读题：绝对差值和"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

