---
title: "3731. 找出缺失的元素"
problem_id: "3731"
slug: "find-missing-elements"
difficulty: "简单"
category: "哈希表"
tags: ["数组", "哈希表", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-missing-elements/"
generated: "2026-12-05"
---

# 3731. 找出缺失的元素

> **难度**：简单　**主题**：数组 · 哈希表 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-missing-elements/)

## 一、题意与约束

给你一个整数数组 `nums` ，数组由若干 <strong>互不相同</strong> 的整数组成。

数组 `nums` 原本包含了某个范围内的 <strong>所有整数</strong>。但现在，其中可能 <strong>缺失</strong> 部分整数。

该范围内的 <strong>最小</strong>整数和 <strong>最大</strong>整数仍然存在于 `nums` 中。

返回一个 <strong>有序</strong>列表，包含该范围内缺失的所有整数，并 <strong>按从小到大排序</strong>。如果没有缺失的整数，返回一个 <strong>空</strong>列表。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,4,2,5]

<strong>输出：</strong> [3]

<strong>解释：</strong>

最小整数为 1，最大整数为 5，因此完整的范围应为 `[1,2,3,4,5]`。其中只有 3 缺失。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [7,8,6,9]

<strong>输出：</strong> []

<strong>解释：</strong>

最小整数为 6，最大整数为 9，因此完整的范围为 `[6,7,8,9]`。所有整数均已存在，因此没有缺失的整数。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [5,1]

<strong>输出：</strong> [2,3,4]

<strong>解释：</strong>

最小整数为 1，最大整数为 5，因此完整的范围应为 `[1,2,3,4,5]`。缺失的整数为 2、3 和 4。

<strong>提示：</strong>

- `2 <= nums.length <= 100`

- `1 <= nums[i] <= 100`

## 二、思考过程

先抓住题目的对象与目标：**找出缺失的元素**。它被标记为「数组、哈希表、排序」，难度为「简单」。

第一层思考：需要频繁回答“这个值出现过吗/出现几次/上次在哪里”。哈希表把查询从线性比较降为期望常数时间，用空间换时间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **哈希表**。形式化建模如下：

把值域 $U$ 映射到桶数组 $B[0..m-1]$：
$$h:U\to\lbrace 0,\ldots,m-1\rbrace.$$
理想均匀假设下，单次查找的期望代价为 $O(1+\alpha)$，其中 $\alpha=n/m$ 为装载因子。若用链地址法，桶内比较次数服从参数很小的分布。

![哈希表结构示意图](../assets/diagrams/hash.svg)

*图：桶与链地址法：键经哈希进入桶，冲突串成链。*

## 四、算法设计

1. 选择键与值
2. 边扫描边插入/查询
3. 命中时更新答案
4. 处理重复键

## 五、代码实现

```python3
from typing import List

class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        lo, hi = min(nums), max(nums)
        have = set(nums)
        return [x for x in range(lo, hi + 1) if x not in have]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 7 行：`return [x for x in range(lo, hi + 1) if x not in have]` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 7 行 `return [x for x in range(lo, hi + 1) if x not in have]` |

代码的骨架是“维护 哈希表 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

每个键经同一哈希函数落入唯一桶；插入与查询访问同一桶，故能找回全部同键记录。

## 八、复杂度分析

- **时间**：期望 O(n)，最坏 O(n²)（哈希退化时）
- **空间**：O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 键是否存在与键值为 0 的区分
- 重复元素计数
- 哈希冲突与最坏复杂度

## 十、算法地图

```mermaid
flowchart LR
    A["读题：找出缺失的元素"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

