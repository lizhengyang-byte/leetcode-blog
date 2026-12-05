---
title: "3876. 构造奇偶一致的数组 II"
problem_id: "3876"
slug: "construct-uniform-parity-array-ii"
difficulty: "中等"
category: "数学"
tags: ["数组", "数学"]
language: "Python 3"
source: "https://leetcode.cn/problems/construct-uniform-parity-array-ii/"
generated: "2026-12-05"
---

# 3876. 构造奇偶一致的数组 II

> **难度**：中等　**主题**：数组 · 数学　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/construct-uniform-parity-array-ii/)

## 一、题意与约束

给你一个长度为 `n` 的数组 `nums1`，其中包含 <strong>互不相同</strong> 的整数。

你需要构造另一个长度为 `n` 的数组 `nums2`，使得 `nums2` 中的元素要么全部为<strong>奇数</strong>，要么全部为<strong>偶数</strong>。

对于每个下标 `i`，你必须从以下两种选择中 <strong>任选其一</strong>（顺序不限）：

- `nums2[i] = nums1[i]`​​​​​​​

- `nums2[i] = nums1[i] - nums1[j]`，其中 `j != i`，且满足 `nums1[i] - nums1[j] >= 1`

如果能够构造出满足条件的数组，则返回 `true`；否则，返回 `false`。

<strong>示例 1：</strong>

<strong>输入：</strong> nums1 = [1,4,7]

<strong>输出：</strong> true

<strong>解释：</strong>​​​​​​​​​​​​​​

- 设置 `nums2[0] = nums1[0] = 1`。

- 设置 `nums2[1] = nums1[1] - nums1[0] = 4 - 1 = 3`。

- 设置 `nums2[2] = nums1[2] = 7`。

- `nums2 = [1, 3, 7]`，所有元素均为奇数。因此答案为 `true`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums1 = [2,3]

<strong>输出：</strong> false

<strong>解释：</strong>

无法构造出满足所有元素奇偶性相同的 `nums2`。因此答案为 `false`。

<strong>示例 3：</strong>

<strong>输入：</strong> nums1 = [4,6]

<strong>输出：</strong> true

<strong>解释：</strong>

- 设置 `nums2[0] = nums1[0] = 4`。

- 设置 `nums2[1] = nums1[1] = 6`。

- `nums2 = [4, 6]`，所有元素均为偶数。因此答案为 `true`。

<strong>提示：</strong>

- `1 <= n == nums1.length <= 10⁵`

- `1 <= nums1[i] <= 10⁹`

- `nums1` 中的所有整数互不相同。

## 二、思考过程

先抓住题目的对象与目标：**构造奇偶一致的数组 II**。它被标记为「数组、数学」，难度为「中等」。

第一层思考：先寻找不变量与封闭形式：模运算、最大公约数、组合计数或奇偶性往往能把模拟降为公式。计算时注意溢出、取模与边界。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **数学**。形式化建模如下：

若运算在模 $m$ 下进行，则利用同余关系
$$a\equiv b\pmod m\ \Rightarrow\ f(a)\equiv f(b)\pmod m.$$
快速幂把 $a^n$ 拆成二进制乘积，递归式 $a^n=(a^{n/2})^2$（偶）或 $a(a^{(n-1)/2})^2$（奇），深度 $O(\log n)$。

![数学结构示意图](../assets/diagrams/math.svg)

*图：公式化：同余、最大公约数与快速幂。*

## 四、算法设计

1. 化为公式或同余式
2. 预处理必要数表
3. 按公式计算
4. 处理溢出与边界

## 五、代码实现

```python3
from typing import List
from bisect import bisect_left

class Solution:
    def uniformArray(self, nums1: List[int]) -> bool:
        vals = {0: [], 1: []}
        for x in nums1:
            vals[x & 1].append(x)
        vals[0].sort()
        vals[1].sort()
        for t in (0, 1):
            ok = True
            for x in nums1:
                if (x & 1) == t:
                    continue
                need = (x & 1) ^ t
                if bisect_left(vals[need], x) == 0:
                    ok = False
                    break
            if ok:
                return True
        return False

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 7 行：`for x in nums1:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 21 行 `return True`；第 22 行 `return False` |

代码的骨架是“维护 数学 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

按定义展开或对指数/规模归纳；模运算保持同余，快速幂每轮规模减半，故结果与复杂度均成立。

## 八、复杂度分析

- **时间**：O(log n)（快速幂/欧几里得）或 O(n)（线性筛/组合递推）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 整数溢出
- 负数取模
- 0 与 1 的边界

## 十、算法地图

```mermaid
flowchart LR
    A["读题：构造奇偶一致的数组 II"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

