---
title: "3471. 找出最大的几近缺失整数"
problem_id: "3471"
slug: "find-the-largest-almost-missing-integer"
difficulty: "简单"
category: "哈希表"
tags: ["数组", "哈希表"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-the-largest-almost-missing-integer/"
generated: "2026-12-05"
---

# 3471. 找出最大的几近缺失整数

> **难度**：简单　**主题**：数组 · 哈希表　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-the-largest-almost-missing-integer/)

## 一、题意与约束

给你一个整数数组 `nums` 和一个整数 `k` 。

如果整数 `x` 恰好仅出现在 `nums` 中的一个大小为 `k` 的子数组中，则认为 `x` 是 `nums` 中的几近缺失（<strong>almost missing</strong>）整数。

返回 `nums` 中 <strong>最大的几近缺失</strong> 整数，如果不存在这样的整数，返回 `-1` 。

<strong>子数组</strong> 是数组中的一个连续元素序列。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [3,9,2,1,7], k = 3

<strong>输出：</strong>7

<strong>解释：</strong>

- 1 出现在两个大小为 3 的子数组中：`[9, 2, 1]`、`[2, 1, 7]`

- 2 出现在三个大小为 3 的子数组中：`[3, 9, 2]`、`[9, 2, 1]`、`[2, 1, 7]`

- 3 出现在一个大小为 3 的子数组中：`[3, 9, 2]`

- 7 出现在一个大小为 3 的子数组中：`[2, 1, 7]`

- 9 出现在两个大小为 3 的子数组中：`[3, 9, 2]`、`[9, 2, 1]`

返回 7 ，因为它满足题意的所有整数中最大的那个。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [3,9,7,2,1,7], k = 4

<strong>输出：</strong>3

<strong>解释：</strong>

- 1 出现在两个大小为 4 的子数组中：`[9, 7, 2, 1]`、`[7, 2, 1, 7]`

- 2 出现在三个大小为 4 的子数组中：`[3, 9, 7, 2]`、`[9, 7, 2, 1]`、`[7, 2, 1, 7]`

- 3 出现在一个大小为 4 的子数组中：`[3, 9, 7, 2]`

- 7 出现在三个大小为 4 的子数组中：`[3, 9, 7, 2]`、`[9, 7, 2, 1]`、`[7, 2, 1, 7]`

- 9 出现在两个大小为 4 的子数组中：`[3, 9, 7, 2]`、`[9, 7, 2, 1]`

返回 3 ，因为它满足题意的所有整数中最大的那个。

<strong>示例 3：</strong>

<strong>输入：</strong>nums = [0,0], k = 1

<strong>输出：</strong>-1

<strong>解释：</strong>

不存在满足题意的整数。

<strong>提示：</strong>

- `1 <= nums.length <= 50`

- `0 <= nums[i] <= 50`

- `1 <= k <= nums.length`

## 二、思考过程

先抓住题目的对象与目标：**找出最大的几近缺失整数**。它被标记为「数组、哈希表」，难度为「简单」。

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
    def largestInteger(self, nums: List[int], k: int) -> int:
        n = len(nums)
        if k == n:
            return max(nums)
        pos = {}
        for i, v in enumerate(nums):
            pos.setdefault(v, []).append(i)
        def count_windows(ps):
            intervals = []
            for p in ps:
                lo = max(0, p - k + 1)
                hi = min(p, n - k)
                if lo <= hi:
                    intervals.append((lo, hi))
            intervals.sort()
            total = 0
            cl = -1
            cr = -1
            for lo, hi in intervals:
                if lo > cr:
                    if cr >= 0:
                        total += cr - cl + 1
                    cl, cr = lo, hi
                else:
                    cr = max(cr, hi)
            if cr >= 0:
                total += cr - cl + 1
            return total
        best = -1
        for v, ps in pos.items():
            if count_windows(ps) == 1:
                best = max(best, v)
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 7 行：`for i, v in enumerate(nums):` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 5 行 `return max(nums)`；第 29 行 `return total` |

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
    A["读题：找出最大的几近缺失整数"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

