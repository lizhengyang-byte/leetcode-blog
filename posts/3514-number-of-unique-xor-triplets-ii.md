---
title: "3514. 不同 XOR 三元组的数目 II"
problem_id: "3514"
slug: "number-of-unique-xor-triplets-ii"
difficulty: "中等"
category: "回溯与搜索"
tags: ["位运算", "数组", "数学", "枚举"]
language: "Python 3"
source: "https://leetcode.cn/problems/number-of-unique-xor-triplets-ii/"
generated: "2026-12-04"
---

# 3514. 不同 XOR 三元组的数目 II

> **难度**：中等　**主题**：位运算 · 数组 · 数学 · 枚举　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/number-of-unique-xor-triplets-ii/)

## 一、题意与约束

给你一个整数数组 `nums` 。

<strong>XOR 三元组</strong> 定义为三个元素的异或值 `nums[i] XOR nums[j] XOR nums[k]`，其中 `i <= j <= k`。

返回所有可能三元组 `(i, j, k)` 中 <strong>不同</strong>的 XOR 值的数量。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,3]

<strong>输出：</strong> 2

<strong>解释：</strong>

所有可能的 XOR 三元组值为：

- `(0, 0, 0) → 1 XOR 1 XOR 1 = 1`

- `(0, 0, 1) → 1 XOR 1 XOR 3 = 3`

- `(0, 1, 1) → 1 XOR 3 XOR 3 = 1`

- `(1, 1, 1) → 3 XOR 3 XOR 3 = 3`

不同的 XOR 值为 `{1, 3}` 。因此输出为 2 。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [6,7,8,9]

<strong>输出：</strong> 4

<strong>解释：</strong>

不同的 XOR 值为 `{6, 7, 8, 9}` 。因此输出为 4 。

<strong>提示：</strong>

- `1 <= nums.length <= 1500`

- `1 <= nums[i] <= 1500`

## 二、思考过程

先抓住题目的对象与目标：**不同 XOR 三元组的数目 II**。它被标记为「位运算、数组、数学、枚举」，难度为「中等」。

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
class Solution:
    def uniqueXorTriplets(self, nums: List[int]) -> int:
        vals = set(nums)
        m = 1
        while m < 2048:
            m <<= 1
        f = [0] * m
        for v in vals:
            f[v] = 1
        # FWHT
        h = 1
        while h < m:
            for i in range(0, m, h * 2):
                for j in range(i, i + h):
                    x = f[j]
                    y = f[j + h]
                    f[j] = x + y
                    f[j + h] = x - y
            h <<= 1
        for i in range(m):
            f[i] = f[i] ** 3
        h = 1
        while h < m:
            for i in range(0, m, h * 2):
                for j in range(i, i + h):
                    x = f[j]
                    y = f[j + h]
                    f[j] = x + y
                    f[j + h] = x - y
            h <<= 1
        cnt = 0
        for i in range(m):
            if f[i] // m > 0:
                cnt += 1
        return cnt

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 10 处循环；首个循环在第 5 行：`while m < 2048:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引 |
| 返回 | 第 35 行 `return cnt` |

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
    A["读题：不同 XOR 三元组的数目 II"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

