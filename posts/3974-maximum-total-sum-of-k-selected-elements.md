---
title: "3974. K 个元素的最大总和"
problem_id: "3974"
slug: "maximum-total-sum-of-k-selected-elements"
difficulty: "中等"
category: "排序与选择"
tags: ["贪心", "数组", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-total-sum-of-k-selected-elements/"
generated: "2026-12-05"
---

# 3974. K 个元素的最大总和

> **难度**：中等　**主题**：贪心 · 数组 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-total-sum-of-k-selected-elements/)

## 一、题意与约束

给你一个整数数组 `nums`，以及两个整数 `k` 和 `mul`。

从 `nums` 中选出 <strong>恰好</strong> `k` 个元素。你可以按照任意顺序逐个处理这些元素。

对于每个被选择的元素，都可以<strong>独立地</strong> 选择以下两种操作之一：

- 将该元素的值 <strong>加</strong>到总和中；或

- 将该元素乘以 `mul` 的<strong>当前</strong> 值，并将结果<strong>加</strong> 到总和中。

每处理一个被选择的元素后，无论选择哪种操作，`mul` 都会 <strong>减少</strong> 1。`mul` 的当前值可能变为 0 或负数。

返回一个整数，表示可能得到的 <strong>最大</strong>总和。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [6,1,2,9], k = 3, mul = 2

<strong>输出：</strong> 26

<strong>解释：</strong>

一种最优方式如下：

- 一种最优选择是 `nums[3] = 9`、`nums[0] = 6` 和 `nums[2] = 2`。

- 先处理 `nums[3] = 9`：选择乘法，因此贡献 `9 * 2 = 18`。此时，`mul` 变为 1。

- 接着处理 `nums[0] = 6`：选择乘法，因此贡献 `6 * 1 = 6`。此时，`mul` 变为 0。

- 最后处理 `nums[2] = 2`：选择直接相加，因此贡献 2。

- 总和为 `18 + 6 + 2 = 26`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [3,7,5,2], k = 2, mul = 4

<strong>输出：</strong> 43

<strong>解释：</strong>

一种最优方式如下：

- 一种最优选择是 `nums[1] = 7` 和 `nums[2] = 5`。

- 先处理 `nums[1] = 7`：选择乘法，因此贡献 `7 * 4 = 28`。此时，`mul` 变为 3。

- 接着处理 `nums[2] = 5`：选择乘法，因此贡献 `5 * 3 = 15`。

- 总和为 `28 + 15 = 43`。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [4,4], k = 1, mul = 1

<strong>输出：</strong> 4

<strong>解释：</strong>

一种最优方式如下：

- 一种最优选择是 `nums[0] = 4`。

- 处理 `nums[0] = 4`：选择乘法，因此贡献 `4 * 1 = 4`。

- 总和为 4。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁵`

- `1 <= k <= nums.length`

- `1 <= mul <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**K 个元素的最大总和**。它被标记为「贪心、数组、排序」，难度为「中等」。

第一层思考：排序把无序集合变成可利用的单调结构；很多“第 k 小/相邻差/区间合并”问题在排序后只需一次线性扫描。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **排序与选择**。形式化建模如下：

排序建立全序关系 $\preceq$，使任意相邻元素满足 $a_i\preceq a_{i+1}$。比较排序的决策树下界为
$$T(n)\ge \log_2(n!)=\Theta(n\log n).$$
排序后，第 $k$ 小、相邻差与区间合并都可在线性扫描中解决。

![排序与选择结构示意图](../assets/diagrams/sort.svg)

*图：排序把无序集合变成单调序列。*

## 四、算法设计

1. 确定排序键
2. 排序或维护前 k
3. 线性扫描统计
4. 输出结果

## 五、代码实现

```python3
class Solution:
    def maxSum(self, nums: list[int], k: int, mul: int) -> int:
        a = sorted(nums, reverse=True)[:k]
        coeff = [max(1, mul - j) for j in range(k)]
        coeff.sort(reverse=True)
        return sum(x * c for x, c in zip(a, coeff))

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 4 行：`coeff = [max(1, mul - j) for j in range(k)]` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 6 行 `return sum(x * c for x, c in zip(a, coeff))` |

代码的骨架是“维护 排序与选择 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

比较排序的每次交换消除一个逆序；排序后全序成立。基于比较的决策树下界由 $n!$ 种可能排列推出。

## 八、复杂度分析

- **时间**：O(n log n)（比较排序）或 O(n + k)（计数排序）
- **空间**：O(n) 或 O(1)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 比较器是否满足全序
- 相同键的稳定性
- 第 k 小从 0 还是 1 开始

## 十、算法地图

```mermaid
flowchart LR
    A["读题：K 个元素的最大总和"] --> B["抽象：排序与选择"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **排序与选择** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

