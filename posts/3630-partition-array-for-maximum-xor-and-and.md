---
title: "3630. 划分数组得到最大异或运算和与运算之和"
problem_id: "3630"
slug: "partition-array-for-maximum-xor-and-and"
difficulty: "困难"
category: "回溯与搜索"
tags: ["贪心", "位运算", "数组", "数学", "枚举"]
language: "Python 3"
source: "https://leetcode.cn/problems/partition-array-for-maximum-xor-and-and/"
generated: "2026-12-05"
---

# 3630. 划分数组得到最大异或运算和与运算之和

> **难度**：困难　**主题**：贪心 · 位运算 · 数组 · 数学 · 枚举　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/partition-array-for-maximum-xor-and-and/)

## 一、题意与约束

给你一个整数数组 `nums`。

将数组划分为 <strong>三</strong>个（可以为空）子序列 `A`、`B` 和 `C`，使得 `nums` 中的每个元素 <strong>恰好</strong>属于一个子序列。

你的目标是 <strong>最大化</strong>以下值：`XOR(A) + AND(B) + XOR(C)`

其中：

- `XOR(arr)` 表示 `arr` 中所有元素的按位异或结果。如果 `arr` 为空，结果定义为 0。

- `AND(arr)` 表示 `arr` 中所有元素的按位与结果。如果 `arr` 为空，结果定义为 0。

返回可实现的最 <strong>大</strong> 值。

<strong>注意:</strong> 如果有多种划分方式得到相同的 <strong>最大</strong>和，你可以按其中任何一种划分。

<strong>子序列</strong>是指一个数组通过删除一些或不删除任何元素，不改变剩余元素的顺序得到的元素序列。

<strong>示例 1:</strong>

<strong>输入:</strong> nums = [2,3]

<strong>输出:</strong> 5

<strong>解释:</strong>

一个最优划分是：

- `A = [3], XOR(A) = 3`

- `B = [2], AND(B) = 2`

- `C = [], XOR(C) = 0`

最大值为: `XOR(A) + AND(B) + XOR(C) = 3 + 2 + 0 = 5`。因此，答案是 5。

<strong>示例 2:</strong>

<strong>输入:</strong> nums = [1,3,2]

<strong>输出:</strong> 6

<strong>解释:</strong>

一个最优划分是：

- `A = [1], XOR(A) = 1`

- `B = [2], AND(B) = 2`

- `C = [3], XOR(C) = 3`

最大值为: `XOR(A) + AND(B) + XOR(C) = 1 + 2 + 3 = 6`。因此，答案是 6。

<strong>示例 3:</strong>

<strong>输入:</strong> nums = [2,3,6,7]

<strong>输出:</strong> 15

<strong>解释:</strong>

一个最优划分是：

- `A = [7], XOR(A) = 7`

- `B = [2,3], AND(B) = 2`

- `C = [6], XOR(C) = 6`

最大值为: `XOR(A) + AND(B) + XOR(C) = 7 + 2 + 6 = 15`。因此，答案是 15。

<strong>提示:</strong>

- `1 <= nums.length <= 19`

- `1 <= nums[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**划分数组得到最大异或运算和与运算之和**。它被标记为「贪心、位运算、数组、数学」，难度为「困难」。

第一层思考：把解空间看成一棵决策树：每层做一个选择，进入下一层，失败则撤销选择。剪枝的本质是提前证明某个分支不可能产生更优解。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **回溯与搜索**。形式化建模如下：

解空间是一棵决策树，根为空选择，深度为决策步数。搜索复杂度为
$$O\left(\sum_{d=0}^{D} b_d\right),$$
其中 $b_d$ 是第 $d$ 层有效分支数。剪枝通过证明“该子树不可能优于当前界”来减少 $b_d$。

![回溯与搜索结构示意图](../assets/diagrams/backtrack.svg)

*图：决策树：进入分支、失败撤销、剪枝提前否定。*

## 四、算法设计

1. 确定每层决策
2. 尝试候选并递归
3. 失败撤销
4. 达到目标更新答案/剪枝

## 五、代码实现

```python3
from typing import List

class Solution:
    def maximizeXorAndXor(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 3:
            return sum(nums)
        m = 1 << n
        ands = [0] * m
        xors = [0] * m
        ors = [0] * m
        for i, x in enumerate(nums):
            hb = 1 << i
            for j in range(hb):
                k = hb | j
                ands[k] = x if j == 0 else ands[j] & x
                xors[k] = xors[j] ^ x
                ors[k] = ors[j] | x

        def gen(ma):
            cur = ma
            while cur:
                yield cur
                cur = (cur - 1) & ma
                if cur * 2 < ma:
                    break

        ans = 0
        for ma1 in range(m):
            ma2 = m - 1 - ma1
            if ands[ma1] + ors[ma2] * 2 - xors[ma2] <= ans:
                continue
            cand = 0
            for sub in gen(ma2):
                v = xors[sub] + xors[ma2 ^ sub]
                if v > cand:
                    cand = v
            cand = ands[ma1] + cand
            if cand > ans:
                ans = cand
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 12 行：`for i, x in enumerate(nums):` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 7 行 `return sum(nums)`；第 41 行 `return ans` |

代码的骨架是“维护 回溯与搜索 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

搜索树覆盖全部决策组合；撤销操作恢复现场，保证不同分支互不污染；剪枝只删除可证明不优的分支。

## 八、复杂度分析

- **时间**：O(搜索树节点数)，最坏指数级；需靠剪枝控制
- **空间**：O(递归深度) 及状态存储

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 撤销是否完整
- 重复分支剪枝
- 递归终止条件

## 十、算法地图

```mermaid
flowchart LR
    A["读题：划分数组得到最大异或运算和与运算之和"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

