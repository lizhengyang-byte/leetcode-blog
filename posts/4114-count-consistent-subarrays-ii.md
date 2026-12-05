---
title: "4114. 统计一致子数组数目 II"
problem_id: "4114"
slug: "count-consistent-subarrays-ii"
difficulty: "困难"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/count-consistent-subarrays-ii/"
generated: "2026-12-05"
---

# 4114. 统计一致子数组数目 II

> **难度**：困难　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-consistent-subarrays-ii/)

## 一、题意与约束

给你一个整数数组 `nums`。

如果一个子数组中所有元素的 <strong>按位与</strong>运算结果等于该子数组的 <strong>最小值</strong>，则称该子数组为 <strong>一致子数组</strong>。

返回 `nums` 中 <strong>一致子数组</strong>的个数。

<strong>子数组</strong>是数组中一个连续、非空的元素序列。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [5,3,1,2]

<strong>输出：</strong> 6

<strong>解释：</strong>

以下子数组是一致子数组：

| 子数组 | 包含的值 | 按位与 | 最小值 |
| --- | --- | --- | --- |
| nums[0..0] | [5] | 5 | 5 |
| nums[1..1] | [3] | 3 | 3 |
| nums[2..2] | [1] | 1 | 1 |
| nums[3..3] | [2] | 2 | 2 |
| nums[1..2] | [3, 1] | 3 & 1 = 1 | 1 |
| nums[0..2] | [5, 3, 1] | 5 & 3 & 1 = 1 | 1 |

因此，一致子数组的个数为 6。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [1,1,1]

<strong>输出：</strong> 6

<strong>解释：</strong>

对于每个子数组，其按位与运算结果和最小值均等于 1。因此，答案为 6。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [0]

<strong>输出：</strong> 1

<strong>解释：</strong>

唯一的子数组是 `[0]`，其按位与运算结果和最小值均为 0。因此，答案为 1。

<strong>提示：</strong>

- `1 <= nums.length <= 2 * 10⁵`

- `0 <= nums[i] <= 10⁶`

## 二、思考过程

先抓住题目的对象与目标：**统计一致子数组数目 II**。它被标记为「基础算法」，难度为「困难」。

第一层思考：先把输入、输出与约束形式化，再寻找可复用的子结构；用不变量约束每一步，最后检查边界与复杂度。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **综合算法**。形式化建模如下：

将问题抽象为状态空间 $(X,\to)$，解是一条从初始状态到目标状态的路径。若状态数为 $N$、平均分支为 $b$，朴素搜索代价约为 $O(b^d)$；利用记忆化或单调性可把已计算状态折叠为 $O(N)$。

![综合算法结构示意图](../assets/diagrams/general.svg)

*图：四步框架：形式化、建模、求解、验证。*

## 四、算法设计

1. 形式化输入输出
2. 选择状态表示
3. 迭代或递归求解
4. 验证边界

## 五、代码实现

```python3

class Solution:
    def countConsistent(self, nums: List[int]) -> int:
        n = len(nums)
        B = 20
        # prev index (strictly less than i) where bit b is missing
        last_missing = [-1] * B
        prev_bad = [[-1] * n for _ in range(B)]
        for i in range(n):
            v = nums[i]
            for b in range(B):
                prev_bad[b][i] = last_missing[b]
                if not (v >> b) & 1:
                    last_missing[b] = i
        nxt = [n] * B
        next_bad = [[n] * n for _ in range(B)]
        for i in range(n - 1, -1, -1):
            v = nums[i]
            for b in range(B):
                next_bad[b][i] = nxt[b]
                if not (v >> b) & 1:
                    nxt[b] = i
        # nearest smaller-or-equal to the left, strictly smaller to the right
        Lb = [0] * n
        stack = []
        for i in range(n):
            v = nums[i]
            while stack and nums[stack[-1]] > v:
                stack.pop()
            Lb[i] = stack[-1] if stack else -1
            stack.append(i)
        Rb = [0] * n
        stack = []
        for i in range(n - 1, -1, -1):
            v = nums[i]
            while stack and nums[stack[-1]] >= v:
                stack.pop()
            Rb[i] = stack[-1] if stack else n
            stack.append(i)
        ans = 0
        for i in range(n):
            v = nums[i]
            pl = Lb[i]
            pr = Rb[i]
            bits = []
            b = 0
            x = v
            while x:
                if x & 1:
                    bits.append(b)
                x >>= 1
                b += 1
            if not bits:
                # v == 0: any subarray entirely zeros with min 0 has AND 0
                # handled by bits empty => mask 0, all elements ok
                pass
            badl = -1
            badr = n
            for b in bits:
                pb = prev_bad[b]
                if pb[i] > badl:
                    badl = pb[i]
                nb2 = next_bad[b]
                if nb2[i] < badr:
                    badr = nb2[i]
            if badl < pl:
                badl = pl
            if badr > pr:
                badr = pr
            ans += (i - badl) * (badr - i)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 13 处循环；首个循环在第 8 行：`prev_bad = [[-1] * n for _ in range(B)]` |
| 分支 | 10 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 栈保存待处理状态 |
| 返回 | 第 71 行 `return ans` |

代码的骨架是“维护 综合算法 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对状态数或递归深度归纳：初始状态正确；每次转移只依赖已证明正确的状态，终止时得到目标解。

## 八、复杂度分析

- **时间**：O(n)（线性扫描）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 输入为空
- 答案不存在
- 极端数据规模

## 十、算法地图

```mermaid
flowchart LR
    A["读题：统计一致子数组数目 II"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

