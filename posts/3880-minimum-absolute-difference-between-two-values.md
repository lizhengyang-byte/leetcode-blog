---
title: "3880. 两个值之间的最小绝对差值"
problem_id: "3880"
slug: "minimum-absolute-difference-between-two-values"
difficulty: "简单"
category: "回溯与搜索"
tags: ["数组", "枚举"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-absolute-difference-between-two-values/"
generated: "2026-12-05"
---

# 3880. 两个值之间的最小绝对差值

> **难度**：简单　**主题**：数组 · 枚举　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-absolute-difference-between-two-values/)

## 一、题意与约束

给你一个只包含 0、1 和 2 的整数数组 `nums`。

如果 `nums[i] == 1` 且 `nums[j] == 2`，则称下标对 `(i, j)` 为 <strong>有效</strong> 的。

请返回所有有效下标对中 `i` 和 `j` 之间的 <strong>最小</strong> 绝对差。如果不存在有效下标对，则返回 -1。

下标 `i` 和 `j` 之间的绝对差定义为 `abs(i - j)`。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,0,0,2,0,1]

<strong>输出：</strong> 2

<strong>解释：</strong>

有效下标对有：

- (0, 3)，其绝对差为 `abs(0 - 3) = 3`。

- (5, 3)，其绝对差为 `abs(5 - 3) = 2`。

因此，结果是 2。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [1,0,1,0]

<strong>输出：</strong> -1

<strong>解释：</strong>

数组中不存在有效下标对，因此结果是 -1。

<strong>提示：</strong>

- `1 <= nums.length <= 100`

- `0 <= nums[i] <= 2`

## 二、思考过程

先抓住题目的对象与目标：**两个值之间的最小绝对差值**。它被标记为「数组、枚举」，难度为「简单」。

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
    def minAbsoluteDifference(self, nums: List[int]) -> int:
        last1 = last2 = -1
        ans = 10 ** 9
        for i, x in enumerate(nums):
            if x == 1:
                last1 = i
                if last2 != -1:
                    ans = min(ans, abs(i - last2))
            elif x == 2:
                last2 = i
                if last1 != -1:
                    ans = min(ans, abs(last1 - i))
        return ans if ans < 10 ** 9 else -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 7 行：`for i, x in enumerate(nums):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 16 行 `return ans if ans < 10 ** 9 else -1` |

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
    A["读题：两个值之间的最小绝对差值"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

