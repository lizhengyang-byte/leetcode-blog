---
title: "3937. 使数组变为模交替数组的最少操作次数 I"
problem_id: "3937"
slug: "minimum-operations-to-make-array-modulo-alternating-i"
difficulty: "中等"
category: "回溯与搜索"
tags: ["数组", "枚举"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-operations-to-make-array-modulo-alternating-i/"
generated: "2026-12-05"
---

# 3937. 使数组变为模交替数组的最少操作次数 I

> **难度**：中等　**主题**：数组 · 枚举　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-operations-to-make-array-modulo-alternating-i/)

## 一、题意与约束

给你一个整数数组 `nums` 和一个整数 `k` 。

在一步操作中，你可以将 `nums` 中的任意元素 <strong>增加</strong> 或 <strong>减少</strong> 1 。

如果存在两个 <strong>不同</strong> 的整数 `x` 和 `y` （`0 <= x, y < k`）满足以下条件，则称数组为 <strong>模交替</strong> 数组：

- 对于每个 <strong>偶数</strong> 下标 `i` ，`nums[i] % k == x`

- 对于每个 <strong>奇数</strong> 下标 `i` ，`nums[i] % k == y`

返回使 `nums` 成为 <strong>模交替</strong> 数组所需的 <strong>最少</strong> 操作次数。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,4,2,8], k = 3

<strong>输出：</strong> 2

<strong>解释：</strong>

- 让我们为偶数下标选择 `x = 1` ，为奇数下标选择 `y = 2` 。

- 执行以下操作：

- 将 `nums[1] = 4` 增加 1 ，得到 `nums = [1, 5, 2, 8]` 。

- 将 `nums[2] = 2` 减少 1 ，得到 `nums = [1, 5, 1, 8]` 。

- 现在，对于偶数下标，`nums[i] % k = 1` ，对于奇数下标，`nums[i] % k = 2` 。

- 因此，所需的总操作次数为 2 。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [1,1,1], k = 3

<strong>输出：</strong> 1

<strong>解释：</strong>

- 将 `nums[1]` 增加 1 得到 `nums = [1, 2, 1]` ，满足 `x = 1` 且 `y = 2` 的条件。

- 因此，所需的总操作次数为 1 。

<strong>提示：</strong>

- `1 <= nums.length <= 100`

- `1 <= nums[i] <= 10⁹`

- `2 <= k <= 100`

## 二、思考过程

先抓住题目的对象与目标：**使数组变为模交替数组的最少操作次数 I**。它被标记为「数组、枚举」，难度为「中等」。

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
    def minOperations(self, nums: list[int], k: int) -> int:
        even = [nums[i] % k for i in range(0, len(nums), 2)]
        odd = [nums[i] % k for i in range(1, len(nums), 2)]
        def dist(a, b):
            d = abs(a - b); return min(d, k - d)
        ce = [sum(dist(r, x) for r in even) for x in range(k)]
        co = [sum(dist(r, y) for r in odd) for y in range(k)]
        ans = 10**18
        for x in range(k):
            for y in range(k):
                if x != y:
                    ans = min(ans, ce[x] + co[y])
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 3 行：`even = [nums[i] % k for i in range(0, len(nums), 2)]` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 6 行 `d = abs(a - b); return min(d, k - d)`；第 14 行 `return ans` |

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
    A["读题：使数组变为模交替数组的最少操作次数 I"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

