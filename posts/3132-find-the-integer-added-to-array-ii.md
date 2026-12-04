---
title: "3132. 找出与数组相加的整数 II"
problem_id: "3132"
slug: "find-the-integer-added-to-array-ii"
difficulty: "中等"
category: "回溯与搜索"
tags: ["数组", "双指针", "枚举", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-the-integer-added-to-array-ii/"
generated: "2026-12-04"
---

# 3132. 找出与数组相加的整数 II

> **难度**：中等　**主题**：数组 · 双指针 · 枚举 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-the-integer-added-to-array-ii/)

## 一、题意与约束

给你两个整数数组 `nums1` 和 `nums2`。

如果 `nums1` 中存在两个元素，移除这两个元素并将 `x` 加到 `nums1` 剩余的所有元素上（如果 `x` 是负数，则减去 `x`），得到的数组与 `nums2` 相等，则称 `nums2` 可以从 `nums1` 通过一个整数 `x` 到达。当两个数组包含相同的整数且频率相同时，它们被认为是 <strong>相等</strong> 的。

返回能够实现数组相等的 <strong>最小</strong>整数<em></em>`x`<em></em>。

保证 `nums1` 至少可以通过一个 `x` 到达 `nums2`。

<strong>示例 1:</strong>

<strong>输入：</strong>nums1 = [4,20,16,12,8], nums2 = [14,18,10]

<strong>输出：</strong>-2

<strong>解释：</strong>

移除 `nums1` 中下标为 `[0,4]` 的两个元素，并且每个元素与 `-2` 相加后，`nums1` 变为 `[18,14,10]` ，与 `nums2` 相等。

<strong>示例 2:</strong>

<strong>输入：</strong>nums1 = [3,5,5,3], nums2 = [7,7]

<strong>输出：</strong>2

<strong>解释：</strong>

移除 `nums1` 中下标为 `[0,3]` 的两个元素，并且每个元素与 `2` 相加后，`nums1` 变为 `[7,7]` ，与 `nums2` 相等。

<strong>提示：</strong>

- `3 <= nums1.length <= 200`

- `nums2.length == nums1.length - 2`

- `0 <= nums1[i], nums2[i] <= 1000`

- 保证 `nums1` 至少可以通过一个 `x` 到达 `nums2`。

## 二、思考过程

先抓住题目的对象与目标：**找出与数组相加的整数 II**。它被标记为「数组、双指针、枚举、排序」，难度为「中等」。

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
    def minimumAddedInteger(self, nums1: List[int], nums2: List[int]) -> int:
        nums1.sort()
        nums2.sort()
        m = len(nums1)
        cands = {nums2[0] - nums1[a] for a in range(3)}

        def ok(x):
            i = 0
            for y in nums2:
                while i < m and nums1[i] + x != y:
                    i += 1
                if i == m:
                    return False
                i += 1
            return True

        for x in sorted(cands):
            if ok(x):
                return x
        return 0

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 9 行：`cands = {nums2[0] - nums1[a] for a in range(3)}` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 17 行 `return False`；第 19 行 `return True` |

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
    A["读题：找出与数组相加的整数 II"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

