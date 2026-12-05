---
title: "3036. 匹配模式数组的子数组数目 II"
problem_id: "3036"
slug: "number-of-subarrays-that-match-a-pattern-ii"
difficulty: "困难"
category: "哈希表"
tags: ["数组", "String Matching", "哈希函数", "滚动哈希"]
language: "Python 3"
source: "https://leetcode.cn/problems/number-of-subarrays-that-match-a-pattern-ii/"
generated: "2026-12-05"
---

# 3036. 匹配模式数组的子数组数目 II

> **难度**：困难　**主题**：数组 · String Matching · 哈希函数 · 滚动哈希　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/number-of-subarrays-that-match-a-pattern-ii/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始长度为 `n` 的整数数组 `nums` ，和一个下标从 `0` 开始长度为 `m` 的整数数组 `pattern` ，`pattern` 数组只包含整数 `-1` ，`0` 和 `1` 。

大小为 `m + 1` 的子数组 `nums[i..j]` 如果对于每个元素 `pattern[k]` 都满足以下条件，那么我们说这个子数组匹配模式数组 `pattern` ：

- 如果 `pattern[k] == 1` ，那么 `nums[i + k + 1] > nums[i + k]`

- 如果 `pattern[k] == 0` ，那么 `nums[i + k + 1] == nums[i + k]`

- 如果 `pattern[k] == -1` ，那么 `nums[i + k + 1] < nums[i + k]`

请你返回匹配 `pattern` 的 `nums` 子数组的 <strong>数目</strong> 。

<strong>示例 1：</strong>

```
输入：nums = [1,2,3,4,5,6], pattern = [1,1]
输出：4
解释：模式 [1,1] 说明我们要找的子数组是长度为 3 且严格上升的。在数组 nums 中，子数组 [1,2,3] ，[2,3,4] ，[3,4,5] 和 [4,5,6] 都匹配这个模式。
所以 nums 中总共有 4 个子数组匹配这个模式。
```

<strong>示例 2：</strong>

```
输入：nums = [1,4,4,1,3,5,5,3], pattern = [1,0,-1]
输出：2
解释：这里，模式数组 [1,0,-1] 说明我们需要找的子数组中，第一个元素小于第二个元素，第二个元素等于第三个元素，第三个元素大于第四个元素。在 nums 中，子数组 [1,4,4,1] 和 [3,5,5,3] 都匹配这个模式。
所以 nums 中总共有 2 个子数组匹配这个模式。
```

<strong>提示：</strong>

- `2 <= n == nums.length <= 10⁶`

- `1 <= nums[i] <= 10⁹`

- `1 <= m == pattern.length < n`

- `-1 <= pattern[i] <= 1`

## 二、思考过程

先抓住题目的对象与目标：**匹配模式数组的子数组数目 II**。它被标记为「数组、String Matching、哈希函数、滚动哈希」，难度为「困难」。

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
    def countMatchingSubarrays(self, nums: List[int], pattern: List[int]) -> int:
        n = len(nums)
        s = [0] * (n - 1)
        for i in range(n - 1):
            if nums[i + 1] > nums[i]:
                s[i] = 1
            elif nums[i + 1] < nums[i]:
                s[i] = -1
            else:
                s[i] = 0
        m = len(pattern)
        # KMP
        fail = [0] * m
        j = 0
        for i in range(1, m):
            while j and pattern[i] != pattern[j]:
                j = fail[j - 1]
            if pattern[i] == pattern[j]:
                j += 1
            fail[i] = j
        ans = 0
        j = 0
        for x in s:
            while j and x != pattern[j]:
                j = fail[j - 1]
            if x == pattern[j]:
                j += 1
            if j == m:
                ans += 1
                j = fail[j - 1]
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 6 行：`for i in range(n - 1):` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 33 行 `return ans` |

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
    A["读题：匹配模式数组的子数组数目 II"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

