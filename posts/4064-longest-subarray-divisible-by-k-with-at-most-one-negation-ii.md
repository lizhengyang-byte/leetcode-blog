---
title: "4064. 至多一次取反能被 K 整除的最长子数组 II"
problem_id: "4064"
slug: "longest-subarray-divisible-by-k-with-at-most-one-negation-ii"
difficulty: "困难"
category: "二分查找"
tags: ["数组", "哈希表", "二分查找", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/longest-subarray-divisible-by-k-with-at-most-one-negation-ii/"
generated: "2026-12-05"
---

# 4064. 至多一次取反能被 K 整除的最长子数组 II

> **难度**：困难　**主题**：数组 · 哈希表 · 二分查找 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/longest-subarray-divisible-by-k-with-at-most-one-negation-ii/)

## 一、题意与约束

给你一个整数数组 `nums` 和一个整数 `k`。

如果一个子数组的和能够被 `k` 整除，或者在 <strong>将该子数组中的一个元素取反</strong>后能使和被 `k` 整除，则称该子数组是 <strong>有效的</strong>。

将一个元素取反意味着将其值 `x` 替换为 `-x`。

返回 <strong>最长有效子数组的长度</strong>。如果不存在有效的子数组，则返回 0。

<strong>子数组</strong>是数组中一个连续且非空的元素序列。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [4,1,2], k = 3

<strong>输出：</strong> 3

<strong>解释：</strong>

- 整个数组的和为 7，且 `7 % 3 = 1`，因此它不能被 `k = 3` 整除。

- 将 `nums[2] = 2` 取反，其和变为 `4 + 1 − 2 = 3`，能够被 `k` 整除。

- 因此，整个数组是一个有效子数组，其长度为 3。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [5,3,4], k = 7

<strong>输出：</strong> 2

<strong>解释：</strong>

- 整个数组的和为 12，且将其中任何一个元素取反都无法使其和被 7 整除。

- 然而，子数组 `[3, 4]` 的和为 7，无需任何取反操作即可被 `k = 7` 整除。

- 因此，最长有效子数组的长度为 2。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [2,2,5], k = 6

<strong>输出：</strong> 2

<strong>解释：</strong>

- 整个数组的和为 9，且将其中任何一个元素取反都无法使其和被 6 整除。

- 子数组 `[2, 2]` 的和为 4。将其中任意一个元素取反会使其变为 `[-2, 2]` 或 `[2, -2]`，这两者的和皆为 0。

- 因此，最长有效子数组的长度为 2。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `-10⁵<= nums[i] <= 10⁵`

- `1 <= k <= 3000`

## 二、思考过程

先抓住题目的对象与目标：**至多一次取反能被 K 整除的最长子数组 II**。它被标记为「数组、哈希表、二分查找、前缀和」，难度为「困难」。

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
    def longestSubarray(self, nums: list[int], k: int) -> int:
        n=len(nums)
        p=[0]*(n+1)
        for i,x in enumerate(nums): p[i+1]=(p[i]+x)%k
        first=[-1]*k
        for i in range(n+1):
            if first[p[i]]<0: first[p[i]]=i
        order=[q for q in range(k) if first[q]>=0]
        order.sort(key=lambda q:first[q])
        pos=[0]*k
        best=[x if x>=0 else n+1 for x in first]
        ans=0
        for i,x in enumerate(nums):
            a=x%k
            while pos[a]<len(order) and first[order[pos[a]]]<=i:
                q=order[pos[a]]; pos[a]+=1
                t=(q+2*a)%k
                if first[q]<best[t]: best[t]=first[q]
            s=p[i+1]
            if best[s]!=n+1:
                ln=i+1-best[s]
                if ln>ans: ans=ln
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 5 行：`for i,x in enumerate(nums): p[i+1]=(p[i]+x)%k` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 24 行 `return ans` |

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
    A["读题：至多一次取反能被 K 整除的最长子数组 II"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

