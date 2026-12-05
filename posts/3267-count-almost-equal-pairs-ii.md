---
title: "3267. 统计近似相等数对 II"
problem_id: "3267"
slug: "count-almost-equal-pairs-ii"
difficulty: "困难"
category: "哈希表"
tags: ["数组", "哈希表", "计数", "枚举", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-almost-equal-pairs-ii/"
generated: "2026-12-05"
---

# 3267. 统计近似相等数对 II

> **难度**：困难　**主题**：数组 · 哈希表 · 计数 · 枚举 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-almost-equal-pairs-ii/)

## 一、题意与约束

<strong>注意：</strong>在这个问题中，操作次数增加为至多 <strong>两次</strong> 。

给你一个正整数数组 `nums` 。

如果我们执行以下操作 <strong>至多两次</strong> 可以让两个整数 `x` 和 `y` 相等，那么我们称这个数对是 <strong>近似相等</strong> 的：

- 选择 `x` <strong>或者</strong> `y` 之一，将这个数字中的两个数位交换。

请你返回 `nums` 中，下标 `i` 和 `j` 满足 `i < j` 且 `nums[i]` 和 `nums[j]` <strong>近似相等</strong> 的数对数目。

<strong>注意</strong> ，执行操作后得到的整数可以有前导 0 。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [1023,2310,2130,213]

<strong>输出：</strong>4

<strong>解释：</strong>

近似相等数对包括：

- 1023 和 2310 。交换 1023 中数位 1 和 2 ，然后交换数位 0 和 3 ，得到 2310 。

- 1023 和 213 。交换 1023 中数位 1 和 0 ，然后交换数位 1 和 2 ，得到 0213 ，也就是 213 。

- 2310 和 213 。交换 2310 中数位 2 和 0 ，然后交换数位 3 和 2 ，得到 0213 ，也就是 213 。

- 2310 和 2130 。交换 2310 中数位 3 和 1 ，得到 2130 。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [1,10,100]

<strong>输出：</strong>3

<strong>解释：</strong>

近似相等数对包括：

- 1 和 10 。交换 10 中数位 1 和 0 ，得到 01 ，也就是 1 。

- 1 和 100 。交换 100 中数位 1 和从左往右的第二个 0 ，得到 001 ，也就是 1 。

- 10 和 100 。交换 100 中数位 1 和从左往右的第一个 0 ，得到 010 ，也就是 10 。

<strong>提示：</strong>

- `2 <= nums.length <= 5000`

- `1 <= nums[i] < 10⁷`

## 二、思考过程

先抓住题目的对象与目标：**统计近似相等数对 II**。它被标记为「数组、哈希表、计数、枚举」，难度为「困难」。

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
    def countPairs(self, nums: list[int]) -> int:
        freq = {}
        for x in nums:
            s = str(x)
            freq[s] = freq.get(s, 0) + 1
        ans = 0
        for s, k in freq.items():
            if k > 1:
                ans += k * (k - 1) // 2
        def canon(v):
            t = v.lstrip('0')
            return t if t else '0'
        for s, k in freq.items():
            L = len(s)
            cur = {s}
            for _ in range(2):
                nxt = set(cur)
                for v in cur:
                    for i in range(L):
                        for j in range(i + 1, L):
                            if v[i] != v[j]:
                                w = v[:i] + v[j] + v[i+1:j] + v[i] + v[j+1:]
                                nxt.add(w)
                cur = nxt
            for v in cur:
                t = canon(v)
                if t == s:
                    continue
                lt = len(t)
                if lt > L:
                    continue
                if lt < L or t < s:
                    ans += k * freq.get(t, 0)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 4 行：`for x in nums:` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 13 行 `return t if t else '0'`；第 35 行 `return ans` |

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
    A["读题：统计近似相等数对 II"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

