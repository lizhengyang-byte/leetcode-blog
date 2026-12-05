---
title: "3927. 可整除替换后的数组最小元素和"
problem_id: "3927"
slug: "minimize-array-sum-using-divisible-replacements"
difficulty: "中等"
category: "哈希表"
tags: ["贪心", "数组", "哈希表", "数学", "数论"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimize-array-sum-using-divisible-replacements/"
generated: "2026-12-05"
---

# 3927. 可整除替换后的数组最小元素和

> **难度**：中等　**主题**：贪心 · 数组 · 哈希表 · 数学 · 数论　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimize-array-sum-using-divisible-replacements/)

## 一、题意与约束

给你一个整数数组 `nums`。

你可以执行以下操作任意多次：

- 选择两个下标 `a` 和 `b`，且满足 `nums[a] % nums[b] == 0`。

- 将 `nums[a]` 替换为 `nums[b]`。

返回执行任意次操作后，数组可能得到的 <strong>最小</strong>元素和。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [3,6,2]

<strong>输出：</strong> 7

<strong>解释：</strong>

- 选择 `a = 1`、`b = 2`，此时 `nums[a] = 6`，`nums[b] = 2`。由于 `6 % 2 == 0`，将 `nums[1]` 替换为 `nums[2]`。

- 数组变为 `[3, 2, 2]`。

- 之后无法再通过操作减少元素和。因此，最终元素和为 `3 + 2 + 2 = 7`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [4,2,8,3]

<strong>输出：</strong> 9

<strong>解释：</strong>

- 选择 `a = 0`、`b = 1`，此时 `nums[a] = 4`，`nums[b] = 2`。由于 `4 % 2 == 0`，将 `nums[0]` 替换为 `nums[1]`。

- 选择 `a = 2`、`b = 1`，此时 `nums[a] = 8`，`nums[b] = 2`。由于 `8 % 2 == 0`，将 `nums[2]` 替换为 `nums[1]`。

- 数组变为 `[2, 2, 2, 3]`。

- 之后无法再通过操作减少元素和。因此，最终元素和为 `2 + 2 + 2 + 3 = 9`。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [7,5,9]

<strong>输出：</strong> 21

<strong>解释：</strong>

- 不存在满足 `nums[a] % nums[b] == 0` 的下标对 `(a, b)`。

- 因此，无法执行任何操作。元素和保持为 `7 + 5 + 9 = 21`。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**可整除替换后的数组最小元素和**。它被标记为「贪心、数组、哈希表、数学」，难度为「中等」。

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
from collections import Counter

class Solution:
    def minArraySum(self, nums: List[int]) -> int:
        pres = set(nums)
        def reach(x):
            best = x
            d = 1
            while d * d <= x:
                if x % d == 0:
                    if d in pres:
                        best = min(best, d)
                    e = x // d
                    if e in pres:
                        best = min(best, e)
                d += 1
            return best
        return sum(c * reach(x) for x, c in Counter(nums).items())

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 10 行：`while d * d <= x:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 18 行 `return best`；第 19 行 `return sum(c * reach(x) for x, c in Counter(nums).items())` |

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
    A["读题：可整除替换后的数组最小元素和"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

