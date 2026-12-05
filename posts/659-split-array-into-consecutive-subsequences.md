---
title: "659. 分割数组为连续子序列"
problem_id: "659"
slug: "split-array-into-consecutive-subsequences"
difficulty: "中等"
category: "哈希表"
tags: ["贪心", "数组", "哈希表", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/split-array-into-consecutive-subsequences/"
generated: "2026-12-05"
---

# 659. 分割数组为连续子序列

> **难度**：中等　**主题**：贪心 · 数组 · 哈希表 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/split-array-into-consecutive-subsequences/)

## 一、题意与约束

给你一个按 <strong>非递减顺序</strong> 排列的整数数组 `nums` 。

请你判断是否能在将 `nums` 分割成 <strong>一个或多个子序列</strong> 的同时满足下述 <strong>两个</strong> 条件：

- 每个子序列都是一个 <strong>连续递增序列</strong>（即，每个整数 <strong>恰好</strong> 比前一个整数大 <strong>1</strong> ）。

- 所有子序列的长度 <strong>至少</strong> 为 `3`<strong></strong>。

如果可以分割 `nums` 并满足上述条件，则返回 `true` ；否则，返回 `false` 。

<strong>示例 1：</strong>

```
输入：nums = [1,2,3,3,4,5]
输出：true
解释：nums 可以分割成以下子序列：
[1,2,3,3,4,5] --> 1, 2, 3
[1,2,3,3,4,5] --> 3, 4, 5
```

<strong>示例 2：</strong>

```
输入：nums = [1,2,3,3,4,4,5,5]
输出：true
解释：nums 可以分割成以下子序列：
[1,2,3,3,4,4,5,5] --> 1, 2, 3, 4, 5
[1,2,3,3,4,4,5,5] --> 3, 4, 5
```

<strong>示例 3：</strong>

```
输入：nums = [1,2,3,4,4,5]
输出：false
解释：无法将 nums 分割成长度至少为 3 的连续递增子序列。
```

<strong>提示：</strong>

- `1 <= nums.length <= 10⁴`

- `-1000 <= nums[i] <= 1000`

- `nums` 按非递减顺序排列

## 二、思考过程

先抓住题目的对象与目标：**分割数组为连续子序列**。它被标记为「贪心、数组、哈希表、堆」，难度为「中等」。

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
    def isPossible(self, nums: List[int]) -> bool:
        from collections import Counter
        freq = Counter(nums)
        end = Counter()
        for x in nums:
            if freq[x] == 0:
                continue
            freq[x] -= 1
            if end[x-1] > 0:
                end[x-1] -= 1
                end[x] += 1
            elif freq[x+1] > 0 and freq[x+2] > 0:
                freq[x+1] -= 1
                freq[x+2] -= 1
                end[x+2] += 1
            else:
                return False
        return True

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 6 行：`for x in nums:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 18 行 `return False`；第 19 行 `return True` |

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
    A["读题：分割数组为连续子序列"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

