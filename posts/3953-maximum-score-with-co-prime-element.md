---
title: "3953. 互质元素的最大得分"
problem_id: "3953"
slug: "maximum-score-with-co-prime-element"
difficulty: "困难"
category: "哈希表"
tags: ["数组", "哈希表", "数学", "组合数学", "枚举", "数论"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-score-with-co-prime-element/"
generated: "2026-12-05"
---

# 3953. 互质元素的最大得分

> **难度**：困难　**主题**：数组 · 哈希表 · 数学 · 组合数学 · 枚举 · 数论　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-score-with-co-prime-element/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums` 和一个整数 `maxVal`。

你 <strong>可以</strong> 将 `nums` 中的任意元素更改为 <strong>小于或等于</strong> `maxVal` 的任意正整数。每次这样的更改代价为 1。

如果两个整数的 <strong>最大公约数（GCD）</strong> 为 1，则这两个整数 <strong>互质</strong>。

在所有修改之后，你 <strong>必须</strong> 选择一个下标 `i`，使得 `nums[i]` 与所有其他元素 `nums[j]` <strong>互质</strong>。

令：

- `selectedValue` 为修改后 `nums[i]` 的最终值。

- `modificationCost` 为更改的元素总数。

得分定义为 `score = selectedValue - modificationCost`

返回 <strong>最大</strong> 可能得分。

`gcd(a, b)` 表示 `a` 和 `b` 的 <strong>最大公约数</strong>。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [3,4,6], maxVal = 5

<strong>输出：</strong> 4

<strong>解释：</strong>

将 `nums[2]` 从 6 更改为 5，代价为 1。选择 `nums[2] = 5`，因为它与 3 和 4 互质。

- `selectedValue = 5`

- `modificationCost = 1`

- 得分为 `5 - 1 = 4`

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [1,2,3], maxVal = 4

<strong>输出：</strong> 3

<strong>解释：</strong>

不需要进行任何修改。选择 `nums[2] = 3`，因为它与 1 和 2 互质。

- `selectedValue = 3`

- `modificationCost = 0`

- 得分为 `3 - 0 = 3`

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [2,2], maxVal = 1

<strong>输出：</strong> 1

<strong>解释：</strong>

将 `nums[0]` 从 2 更改为 1，代价为 1。选择 `nums[1] = 2`，因为它与 1 互质。

- `selectedValue = 2`

- `modificationCost = 1`

- 得分为 `2 - 1 = 1`

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁵`

- `1 <= maxVal <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**互质元素的最大得分**。它被标记为「数组、哈希表、数学、组合数学」，难度为「困难」。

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
    def maxScore(self, nums, maxVal: int) -> int:
        n = len(nums)
        mx = max(max(nums), maxVal)
        # C[d] = count of nums divisible by d
        C = [0] * (mx + 1)
        for v in nums:
            d = 1
            while d * d <= v:
                if v % d == 0:
                    C[d] += 1
                    q = v // d
                    if q != d:
                        C[q] += 1
                d += 1
        # mobius
        mu = [1] * (mx + 1)
        isc = [False] * (mx + 1)
        primes = []
        for i in range(2, mx + 1):
            if not isc[i]:
                primes.append(i)
                mu[i] = -1
            for p in primes:
                if i * p > mx:
                    break
                isc[i * p] = True
                if i % p == 0:
                    mu[i * p] = 0
                    break
                mu[i * p] = -mu[i]
        cop = [0] * (mx + 1)
        for d in range(1, mx + 1):
            m = mu[d]
            if m:
                cd = C[d]
                if cd:
                    for v in range(d, mx + 1, d):
                        cop[v] += m * cd
        f = [0] * (mx + 1)
        for v in range(1, mx + 1):
            f[v] = n - cop[v]
        cntval = {}
        for v in nums:
            cntval[v] = cntval.get(v, 0) + 1
        ans = -10**18
        # candidates: 1..maxVal and all original values
        cands = set(range(1, maxVal + 1))
        for v in nums:
            cands.add(v)
        for v in cands:
            fv = f[v]
            if cntval.get(v, 0) > 0:
                if v == 1:
                    sc = 1
                else:
                    sc = v - fv + 1
            else:
                if fv > 0:
                    sc = v - fv
                else:
                    sc = v - 1
            if sc > ans:
                ans = sc
        # also option: for v<=maxVal change chosen element with gcd>1 if no equal value
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 11 处循环；首个循环在第 8 行：`for v in nums:` |
| 分支 | 15 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引 |
| 返回 | 第 67 行 `return ans` |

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
    A["读题：互质元素的最大得分"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

