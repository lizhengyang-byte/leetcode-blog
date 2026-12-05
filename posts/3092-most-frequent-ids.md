---
title: "3092. 最高频率的 ID"
problem_id: "3092"
slug: "most-frequent-ids"
difficulty: "中等"
category: "哈希表"
tags: ["数组", "哈希表", "有序集合", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/most-frequent-ids/"
generated: "2026-12-05"
---

# 3092. 最高频率的 ID

> **难度**：中等　**主题**：数组 · 哈希表 · 有序集合 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/most-frequent-ids/)

## 一、题意与约束

你需要在一个集合里动态记录 ID 的出现频率。给你两个长度都为 `n` 的整数数组 `nums` 和 `freq` ，`nums` 中每一个元素表示一个 ID ，对应的 `freq` 中的元素表示这个 ID 在集合中此次操作后需要增加或者减少的数目。

- <strong>增加 ID 的数目：</strong>如果 `freq[i]` 是正数，那么 `freq[i]` 个 ID 为 `nums[i]` 的元素在第 `i` 步操作后会添加到集合中。

- <strong>减少 ID 的数目：</strong>如果 `freq[i]` 是负数，那么 `-freq[i]` 个 ID 为 `nums[i]` 的元素在第 `i` 步操作后会从集合中删除。

请你返回一个长度为 `n` 的数组 `ans` ，其中 `ans[i]` 表示第 `i` 步操作后出现频率最高的 ID <strong>数目</strong> ，如果在某次操作后集合为空，那么 `ans[i]` 为 0 。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [2,3,2,1], freq = [3,2,-3,1]

<strong>输出：</strong>[3,3,2,2]

<strong>解释：</strong>

第 0 步操作后，有 3 个 ID 为 2 的元素，所以 `ans[0] = 3` 。

第 1 步操作后，有 3 个 ID 为 2 的元素和 2 个 ID 为 3 的元素，所以 `ans[1] = 3` 。

第 2 步操作后，有 2 个 ID 为 3 的元素，所以 `ans[2] = 2` 。

第 3 步操作后，有 2 个 ID 为 3 的元素和 1 个 ID 为 1 的元素，所以 `ans[3] = 2` 。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [5,5,3], freq = [2,-2,1]

<strong>输出：</strong>[2,0,1]

<strong>解释：</strong>

第 0 步操作后，有 2 个 ID 为 5 的元素，所以 `ans[0] = 2` 。

第 1 步操作后，集合中没有任何元素，所以 `ans[1] = 0` 。

第 2 步操作后，有 1 个 ID 为 3 的元素，所以 `ans[2] = 1` 。

<strong>提示：</strong>

- `1 <= nums.length == freq.length <= 10⁵`

- `1 <= nums[i] <= 10⁵`

- `-10⁵<= freq[i] <= 10⁵`

- `freq[i] != 0`

- 输入保证任何操作后，集合中的元素出现次数不会为负数。

## 二、思考过程

先抓住题目的对象与目标：**最高频率的 ID**。它被标记为「数组、哈希表、有序集合、堆」，难度为「中等」。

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
import heapq
from collections import defaultdict
from typing import List


class Solution:
    def mostFrequentIDs(self, nums: List[int], freq: List[int]) -> List[int]:
        cnt = defaultdict(int)
        heap = []
        ans = []
        for x, f in zip(nums, freq):
            cnt[x] += f
            heapq.heappush(heap, (-cnt[x], x))
            while heap and -heap[0][0] != cnt[heap[0][1]]:
                heapq.heappop(heap)
            ans.append(-heap[0][0] if heap else 0)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 6 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 11 行：`for x, f in zip(nums, freq):` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；堆维护候选顺序 |
| 返回 | 第 17 行 `return ans` |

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
    A["读题：最高频率的 ID"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

