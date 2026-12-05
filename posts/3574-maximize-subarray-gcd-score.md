---
title: "3574. 最大子数组 GCD 分数"
problem_id: "3574"
slug: "maximize-subarray-gcd-score"
difficulty: "困难"
category: "回溯与搜索"
tags: ["数组", "数学", "枚举", "数论"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximize-subarray-gcd-score/"
generated: "2026-12-05"
---

# 3574. 最大子数组 GCD 分数

> **难度**：困难　**主题**：数组 · 数学 · 枚举 · 数论　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximize-subarray-gcd-score/)

## 一、题意与约束

给你一个正整数数组 `nums` 和一个整数 `k`。

你最多可以执行 `k` 次操作。在每次操作中，你可以选择数组中的一个元素并将其值 <strong>翻倍</strong>。每个元素 <strong>最多</strong>只能翻倍一次。

连续 <strong>子数组</strong>的 <strong>分数</strong>定义为其所有元素的最大公约数 (GCD) 与子数组长度的 <strong>乘积</strong>。

你的任务是返回修改后数组中选择一个连续子数组可以获得的最大 <strong>分数</strong>。

<strong>注意：</strong>

- <strong>子数组</strong>是数组中连续的元素序列。

- 数组的 <strong>最大公约数 (GCD)</strong> 是能整除数组所有元素的最大整数。

<strong>示例 1:</strong>

<strong>输入:</strong> nums = [2,4], k = 1

<strong>输出:</strong> 8

<strong>解释:</strong>

- 使用一次操作将 `nums[0]` 翻倍到 4。修改后的数组变为 `[4, 4]`。

- 子数组 `[4, 4]` 的 GCD 是 4，长度是 2。

- 因此，最大可能分数是 `2 × 4 = 8`。

<strong>示例 2:</strong>

<strong>输入:</strong> nums = [3,5,7], k = 2

<strong>输出:</strong> 14

<strong>解释:</strong>

- 使用一次操作将 `nums[2]` 翻倍到 14。修改后的数组变为 `[3, 5, 14]`。

- 子数组 `[14]` 的 GCD 是 14，长度是 1。

- 因此，最大可能分数是 `1 × 14 = 14`。

<strong>示例 3:</strong>

<strong>输入:</strong> nums = [5,5,5], k = 1

<strong>输出:</strong> 15

<strong>解释:</strong>

- 子数组 `[5, 5, 5]` 的 GCD 是 5，长度是 3。

- 因为翻倍任何元素都不能提高分数，所以最大分数是 `3 × 5 = 15`。

<strong>提示：</strong>

- `1 <= n == nums.length <= 1500`

- `1 <= nums[i] <= 10⁹`

- `1 <= k <= n`

## 二、思考过程

先抓住题目的对象与目标：**最大子数组 GCD 分数**。它被标记为「数组、数学、枚举、数论」，难度为「困难」。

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
from math import gcd
class Solution:
    def maxGCDScore(self, nums: List[int], k: int) -> int:
        n=len(nums);ans=0
        for l in range(n):
            g=0;mn=99;cnt=0;freq=[0]*32
            for r in range(l,n):
                v=nums[r];g=gcd(g,v);e=(v&-v).bit_length()-1
                freq[e]+=1
                if e<mn:mn=e;cnt=1
                elif e==mn:cnt+=1
                gg=g*2 if cnt<=k else g
                sc=(r-l+1)*gg
                if sc>ans:ans=sc
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 6 行：`for l in range(n):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 16 行 `return ans` |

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
    A["读题：最大子数组 GCD 分数"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

