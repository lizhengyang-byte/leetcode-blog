---
title: "2179. 统计数组中好三元组数目"
problem_id: "2179"
slug: "count-good-triplets-in-an-array"
difficulty: "困难"
category: "二分查找"
tags: ["树状数组", "线段树", "数组", "二分查找", "分治", "有序集合", "归并排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-good-triplets-in-an-array/"
generated: "2026-12-05"
---

# 2179. 统计数组中好三元组数目

> **难度**：困难　**主题**：树状数组 · 线段树 · 数组 · 二分查找 · 分治 · 有序集合 · 归并排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-good-triplets-in-an-array/)

## 一、题意与约束

给你两个下标从 <strong>0</strong> 开始且长度为 `n` 的整数数组 `nums1` 和 `nums2` ，两者都是 `[0, 1, ..., n - 1]` 的 <strong>排列</strong> 。

<strong>好三元组</strong>指的是 `3` 个 <strong>互不相同</strong> 的值，且它们在数组 `nums1` 和 `nums2` 中出现顺序保持一致。换句话说，如果我们将 `pos1<sub>v</sub>` 记为值 `v` 在 `nums1` 中出现的位置，`pos2<sub>v</sub>` 为值 `v` 在 `nums2` 中的位置，那么一个好三元组定义为 `0 <= x, y, z <= n - 1` ，且 `pos1<sub>x</sub>< pos1<sub>y</sub>< pos1<sub>z</sub>` 和 `pos2<sub>x</sub>< pos2<sub>y</sub>< pos2<sub>z</sub>` 都成立的 `(x, y, z)` 。

请你返回好三元组的 <strong>总数目</strong> 。

<strong>示例 1：</strong>

```
输入：nums1 = [2,0,1,3], nums2 = [0,1,2,3]
输出：1
解释：
总共有 4 个三元组 (x,y,z) 满足 pos1x < pos1y < pos1z ，分别是 (2,0,1) ，(2,0,3) ，(2,1,3) 和 (0,1,3) 。
这些三元组中，只有 (0,1,3) 满足 pos2x < pos2y < pos2z 。所以只有 1 个好三元组。
```

<strong>示例 2：</strong>

```
输入：nums1 = [4,0,1,3,2], nums2 = [4,1,0,2,3]
输出：4
解释：总共有 4 个好三元组 (4,0,3) ，(4,0,2) ，(4,1,3) 和 (4,1,2) 。
```

<strong>提示：</strong>

- `n == nums1.length == nums2.length`

- `3 <= n <= 10⁵`

- `0 <= nums1[i], nums2[i] <= n - 1`

- `nums1` 和 `nums2` 是 `[0, 1, ..., n - 1]` 的排列。

## 二、思考过程

先抓住题目的对象与目标：**统计数组中好三元组数目**。它被标记为「树状数组、线段树、数组、二分查找」，难度为「困难」。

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
    def goodTriplets(self, nums1: list[int], nums2: list[int]) -> int:
        n = len(nums1)
        pos = [0] * n
        for i, v in enumerate(nums2):
            pos[v] = i
        a = [pos[v] for v in nums1]
        tree = [0] * (n + 1)
        ans = 0
        for j, v in enumerate(a):
            i = v
            s = 0
            while i > 0:
                s += tree[i]
                i -= i & -i
            left = s
            right = (n - 1 - j) - (v - left)
            ans += left * right
            i = v + 1
            while i <= n:
                tree[i] += 1
                i += i & -i
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 6 行：`for i, v in enumerate(nums2):` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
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
    A["读题：统计数组中好三元组数目"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

