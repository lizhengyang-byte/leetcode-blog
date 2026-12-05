---
title: "2040. 两个有序数组的第 K 小乘积"
problem_id: "2040"
slug: "kth-smallest-product-of-two-sorted-arrays"
difficulty: "困难"
category: "二分查找"
tags: ["数组", "二分查找"]
language: "Python 3"
source: "https://leetcode.cn/problems/kth-smallest-product-of-two-sorted-arrays/"
generated: "2026-12-05"
---

# 2040. 两个有序数组的第 K 小乘积

> **难度**：困难　**主题**：数组 · 二分查找　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/kth-smallest-product-of-two-sorted-arrays/)

## 一、题意与约束

给你两个 <strong>从小到大排好序</strong> 且下标从 <strong>0</strong> 开始的整数数组 `nums1` 和 `nums2` 以及一个整数 `k` ，请你返回第<em></em>`k` （从 <strong>1</strong> 开始编号）小的 `nums1[i] * nums2[j]`<em></em>的乘积，其中<em></em>`0 <= i < nums1.length`<em></em>且<em></em>`0 <= j < nums2.length` 。

<strong>示例 1：</strong>

```
输入：nums1 = [2,5], nums2 = [3,4], k = 2
输出：8
解释：第 2 小的乘积计算如下：
- nums1[0] * nums2[0] = 2 * 3 = 6
- nums1[0] * nums2[1] = 2 * 4 = 8
第 2 小的乘积为 8 。
```

<strong>示例 2：</strong>

```
输入：nums1 = [-4,-2,0,3], nums2 = [2,4], k = 6
输出：0
解释：第 6 小的乘积计算如下：
- nums1[0] * nums2[1] = (-4) * 4 = -16
- nums1[0] * nums2[0] = (-4) * 2 = -8
- nums1[1] * nums2[1] = (-2) * 4 = -8
- nums1[1] * nums2[0] = (-2) * 2 = -4
- nums1[2] * nums2[0] = 0 * 2 = 0
- nums1[2] * nums2[1] = 0 * 4 = 0
第 6 小的乘积为 0 。
```

<strong>示例 3：</strong>

```
输入：nums1 = [-2,-1,0,1,2], nums2 = [-3,-1,2,4,5], k = 3
输出：-6
解释：第 3 小的乘积计算如下：
- nums1[0] * nums2[4] = (-2) * 5 = -10
- nums1[0] * nums2[3] = (-2) * 4 = -8
- nums1[4] * nums2[0] = 2 * (-3) = -6
第 3 小的乘积为 -6 。
```

<strong>提示：</strong>

- `1 <= nums1.length, nums2.length <= 5 * 10⁴`

- `-10⁵<= nums1[i], nums2[j] <= 10⁵`

- `1 <= k <= nums1.length * nums2.length`

- `nums1` 和 `nums2` 都是从小到大排好序的。

## 二、思考过程

先抓住题目的对象与目标：**两个有序数组的第 K 小乘积**。它被标记为「数组、二分查找」，难度为「困难」。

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
    def kthSmallestProduct(self, nums1, nums2, k):
        pa=sorted(v for v in nums1 if v>0); na=sorted(-v for v in nums1 if v<0)
        pb=sorted(v for v in nums2 if v>0); nb=sorted(-v for v in nums2 if v<0)
        z1=nums1.count(0); z2=nums2.count(0)
        def count(x):
            c=0
            if x>=0: c+=len(pa)*z2+len(na)*z2+z1*len(pb)+z1*len(nb)+z1*z2
            p=len(pb)-1
            for a in pa:
                while p>=0 and a*pb[p]>x: p-=1
                c+=p+1
            p=len(nb)-1
            for a in na:
                while p>=0 and a*nb[p]>x: p-=1
                c+=p+1
            p=len(nb)
            for a in pa:
                while p>0 and a*nb[p-1] >= -x: p-=1
                c+=len(nb)-p
            p=len(na)
            for b in pb:
                while p>0 and na[p-1]*b >= -x: p-=1
                c+=len(na)-p
            return c
        lo=-10**11; hi=10**11
        while lo<hi:
            m=(lo+hi)//2
            if count(m)>=k: hi=m
            else: lo=m+1
        return lo

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 11 处循环；首个循环在第 3 行：`pa=sorted(v for v in nums1 if v>0); na=sorted(-v for v in nums1 if v<0)` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 25 行 `return c`；第 31 行 `return lo` |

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
    A["读题：两个有序数组的第 K 小乘积"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

