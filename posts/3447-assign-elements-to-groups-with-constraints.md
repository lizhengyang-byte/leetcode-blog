---
title: "3447. 将元素分配给有约束条件的组"
problem_id: "3447"
slug: "assign-elements-to-groups-with-constraints"
difficulty: "中等"
category: "哈希表"
tags: ["数组", "哈希表"]
language: "Python 3"
source: "https://leetcode.cn/problems/assign-elements-to-groups-with-constraints/"
generated: "2026-12-05"
---

# 3447. 将元素分配给有约束条件的组

> **难度**：中等　**主题**：数组 · 哈希表　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/assign-elements-to-groups-with-constraints/)

## 一、题意与约束

给你一个整数数组 `groups`，其中 `groups[i]` 表示第 `i` 组的大小。另给你一个整数数组 `elements`。

请你根据以下规则为每个组分配 <strong>一个</strong>元素：

- 如果 `groups[i]` 能被 `elements[j]` 整除，则下标为 `j` 的元素可以分配给组 `i`。

- 如果有多个元素满足条件，则分配 <strong>最小的下标</strong> `j` 的元素。

- 如果没有元素满足条件，则分配 -1 。

返回一个整数数组 `assigned`，其中 `assigned[i]` 是分配给组 `i` 的元素的索引，若无合适的元素，则为 -1。

<strong>注意：</strong>一个元素可以分配给多个组。

<strong>示例 1：</strong>

<strong>输入：</strong> groups = [8,4,3,2,4], elements = [4,2]

<strong>输出：</strong> [0,0,-1,1,0]

<strong>解释：</strong>

- `elements[0] = 4` 被分配给组 0、1 和 4。

- `elements[1] = 2` 被分配给组 3。

- 无法为组 2 分配任何元素，分配 -1 。

<strong>示例 2：</strong>

<strong>输入：</strong> groups = [2,3,5,7], elements = [5,3,3]

<strong>输出：</strong> [-1,1,0,-1]

<strong>解释：</strong>

- `elements[1] = 3` 被分配给组 1。

- `elements[0] = 5` 被分配给组 2。

- 无法为组 0 和组 3 分配任何元素，分配 -1 。

<strong>示例 3：</strong>

<strong>输入：</strong> groups = [10,21,30,41], elements = [2,1]

<strong>输出：</strong> [0,1,0,1]

<strong>解释：</strong>

`elements[0] = 2` 被分配给所有偶数值的组，而 `elements[1] = 1` 被分配给所有奇数值的组。

<strong>提示：</strong>

- `1 <= groups.length <= 10⁵`

- `1 <= elements.length <= 10⁵`

- `1 <= groups[i] <= 10⁵`

- `1 <= elements[i] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**将元素分配给有约束条件的组**。它被标记为「数组、哈希表」，难度为「中等」。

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
import math
from typing import List

class Solution:
    def assignElements(self, groups: List[int], elements: List[int]) -> List[int]:
        idx = {}
        for j, e in enumerate(elements):
            if e not in idx:
                idx[e] = j
        res = []
        for g in groups:
            best = -1
            for d in range(1, int(math.isqrt(g)) + 1):
                if g % d == 0:
                    for e in (d, g // d):
                        if e in idx and (best == -1 or idx[e] < best):
                            best = idx[e]
            res.append(best)
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 7 行：`for j, e in enumerate(elements):` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 19 行 `return res` |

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
    A["读题：将元素分配给有约束条件的组"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

