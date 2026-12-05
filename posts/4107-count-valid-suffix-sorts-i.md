---
title: "4107. 统计有效后缀排序的数量 I"
problem_id: "4107"
slug: "count-valid-suffix-sorts-i"
difficulty: "中等"
category: "哈希表"
tags: ["数组", "哈希表", "计数"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-valid-suffix-sorts-i/"
generated: "2026-12-05"
---

# 4107. 统计有效后缀排序的数量 I

> **难度**：中等　**主题**：数组 · 哈希表 · 计数　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-valid-suffix-sorts-i/)

## 一、题意与约束

给你两个长度均为 `n` 的整数数组 `nums` 和 `target`。

对于每个下标 `i`，考虑将原数组的<strong>后缀</strong> `nums[i..n - 1]` 按<strong>非递增顺序</strong> 排序。

返回使排序后的数组等于 `target` 的下标 `i` 的数量。

数组的 <strong>后缀</strong>是从任意下标开始并延伸至数组末尾的 子数组。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,2,3], target = [3,2,1]

<strong>输出：</strong> 1

<strong>解释：</strong>

- `i = 0`：排序后的数组为 `[3, 2, 1]`，等于 `target`。

- `i = 1`：排序后的数组为 `[1, 3, 2]`。

- `i = 2`：排序后的数组为 `[1, 2, 3]`。

只有 `i = 0` 符合要求，因此答案为 1。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [1,5,6,4,6], target = [1,5,6,6,4]

<strong>输出：</strong> 2

<strong>解释：</strong>

选择 `i = 2` 或 `i = 3`，排序后都会得到 `[1, 5, 6, 6, 4]`。其他下标均无法得到 `target`。因此，答案为 2。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [7,6,8], target = [8,6,7]

<strong>输出：</strong> 0

<strong>解释：</strong>

分别对从下标 0、1 和 2 开始的后缀排序，会依次得到 `[8, 7, 6]`、`[7, 8, 6]` 和 `[7, 6, 8]`。它们均不等于 `target`，因此答案为 0。

<strong>提示：</strong>

- `1 <= n == nums.length == target.length <= 10⁵`

- `1 <= nums[i], target[i] <= 10⁵`​​​​​​​​​​​​​​

## 二、思考过程

先抓住题目的对象与目标：**统计有效后缀排序的数量 I**。它被标记为「数组、哈希表、计数」，难度为「中等」。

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
    def countSuffix(self, nums: list[int], target: list[int]) -> int:
        n = len(nums)
        lcp = 0
        while lcp < n and nums[lcp] == target[lcp]:
            lcp += 1
        dec = [True] * (n + 1)
        for i in range(n - 2, -1, -1):
            dec[i] = dec[i + 1] and target[i] >= target[i + 1]
        bal = {}
        nonzero = 0
        eq = [False] * n
        for i in range(n - 1, -1, -1):
            a, b = nums[i], target[i]
            bal[a] = bal.get(a, 0) + 1
            if bal[a] == 1:
                nonzero += 1
            elif bal[a] == 0:
                nonzero -= 1
            bal[b] = bal.get(b, 0) - 1
            if bal[b] == 0:
                nonzero -= 1
            elif bal[b] == -1:
                nonzero += 1
            eq[i] = nonzero == 0
        ans = 0
        for i in range(n):
            if i <= lcp and dec[i] and eq[i]:
                ans += 1
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 5 行：`while lcp < n and nums[lcp] == target[lcp]:` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 30 行 `return ans` |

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
    A["读题：统计有效后缀排序的数量 I"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

