---
title: "3572. 选择不同 X 值三元组使 Y 值之和最大"
problem_id: "3572"
slug: "maximize-ysum-by-picking-a-triplet-of-distinct-xvalues"
difficulty: "中等"
category: "哈希表"
tags: ["贪心", "数组", "哈希表", "排序", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximize-ysum-by-picking-a-triplet-of-distinct-xvalues/"
generated: "2026-12-05"
---

# 3572. 选择不同 X 值三元组使 Y 值之和最大

> **难度**：中等　**主题**：贪心 · 数组 · 哈希表 · 排序 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximize-ysum-by-picking-a-triplet-of-distinct-xvalues/)

## 一、题意与约束

给你两个整数数组 `x` 和 `y`，长度均为 `n`。你必须选择三个 <strong>不同</strong>的下标 `i` ，`j` 和 `k`，满足以下条件：

- `x[i] != x[j]`

- `x[j] != x[k]`

- `x[k] != x[i]`

你的目标是在满足这些条件下 <strong>最大化</strong> `y[i] + y[j] + y[k]` 的值。返回通过选择这样一组三元组下标所能获得的 <strong>最大</strong>可能和。

如果不存在这样的三元组，返回 -1。

<strong>示例 1：</strong>

<strong>输入：</strong>x = [1,2,1,3,2], y = [5,3,4,6,2]

<strong>输出：</strong>14

<strong>解释：</strong>

- 选择 `i = 0`（`x[i] = 1`，`y[i] = 5`），`j = 1`（`x[j] = 2`，`y[j] = 3`），`k = 3`（`x[k] = 3`，`y[k] = 6`）。

- 选出的三个 `x` 中的值互不相同。`5 + 3 + 6 = 14` 是我们能获得的最大值。因此输出为 14。

<strong>示例 2：</strong>

<strong>输入：</strong>x = [1,2,1,2], y = [4,5,6,7]

<strong>输出：</strong>-1

<strong>解释：</strong>

- `x` 中只有两个不同的值。因此输出为 -1。

<strong>提示：</strong>

- `n == x.length == y.length`

- `3 <= n <= 10⁵`

- `1 <= x[i], y[i] <= 10⁶`

## 二、思考过程

先抓住题目的对象与目标：**选择不同 X 值三元组使 Y 值之和最大**。它被标记为「贪心、数组、哈希表、排序」，难度为「中等」。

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
class Solution:
    def maxSumDistinctTriplet(self, x: List[int], y: List[int]) -> int:
        best = {}
        for a, b in zip(x, y):
            if a not in best or b > best[a]:
                best[a] = b
        if len(best) < 3:
            return -1
        return sum(sorted(best.values(), reverse=True)[:3])

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 4 行：`for a, b in zip(x, y):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 8 行 `return -1`；第 9 行 `return sum(sorted(best.values(), reverse=True)[:3])` |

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
    A["读题：选择不同 X 值三元组使 Y 值之和最大"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

