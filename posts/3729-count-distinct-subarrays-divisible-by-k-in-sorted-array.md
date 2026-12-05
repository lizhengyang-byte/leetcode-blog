---
title: "3729. 统计有序数组中可被 K 整除的子数组数量"
problem_id: "3729"
slug: "count-distinct-subarrays-divisible-by-k-in-sorted-array"
difficulty: "困难"
category: "哈希表"
tags: ["数组", "哈希表", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-distinct-subarrays-divisible-by-k-in-sorted-array/"
generated: "2026-12-05"
---

# 3729. 统计有序数组中可被 K 整除的子数组数量

> **难度**：困难　**主题**：数组 · 哈希表 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-distinct-subarrays-divisible-by-k-in-sorted-array/)

## 一、题意与约束

给你一个按 <strong>非降序</strong>排列的整数数组 `nums` 和一个正整数 `k`。

如果 `nums` 的某个 <strong>子数组</strong>的元素和可以被 `k` <strong>整除</strong>，则称其为 <strong>良好</strong>子数组。

返回一个整数，表示 `nums` 中 <strong>不同</strong>的 <strong>良好</strong>子数组的数量。

<strong>子数组</strong>是数组中连续且 <strong>非空</strong>的一段元素序列。

当两个子数组的数值序列不同，它们就被视为 <strong>不同</strong>的子数组。例如，在 `[1, 1, 1]` 中，有 3 个 <strong>不同</strong>的子数组，分别是 `[1]`、`[1, 1]` 和 `[1, 1, 1]`。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,2,3], k = 3

<strong>输出：</strong> 3

<strong>解释：</strong>

良好子数组为 `[1, 2]`、`[3]` 和 `[1, 2, 3]`。例如，`[1, 2, 3]` 是良好的，因为其元素和为 `1 + 2 + 3 = 6`，且 `6 % k = 6 % 3 = 0`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [2,2,2,2,2,2], k = 6

<strong>输出：</strong> 2

<strong>解释：</strong>

良好子数组为 `[2, 2, 2]` 和 `[2, 2, 2, 2, 2, 2]`。例如，`[2, 2, 2]` 是良好的，因为其元素和为 `2 + 2 + 2 = 6`，且 `6 % k = 6 % 6 = 0`。

注意，`[2, 2, 2]` 只计数一次。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁹`

- `nums` 为非降序排列。

- `1 <= k <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**统计有序数组中可被 K 整除的子数组数量**。它被标记为「数组、哈希表、前缀和」，难度为「困难」。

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
    def numGoodSubarrays(self, nums: List[int], k: int) -> int:
        cnt=Counter({0:1});ans=0;s=0
        for x in nums:
            s=(s+x)%k;ans+=cnt[s];cnt[s]+=1
        n=len(nums);i=0
        while i<n:
            j=i+1
            while j<n and nums[j]==nums[i]:j+=1
            m=j-i;v=nums[i]%k
            # h*v % k ==0
            for h in range(1,m+1):
                if h*v%k==0:ans-=m-h
            i=j
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 6 行：`for x in nums:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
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
    A["读题：统计有序数组中可被 K 整除的子数组数量"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

