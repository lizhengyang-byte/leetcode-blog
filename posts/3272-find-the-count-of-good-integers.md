---
title: "3272. 统计好整数的数目"
problem_id: "3272"
slug: "find-the-count-of-good-integers"
difficulty: "困难"
category: "哈希表"
tags: ["哈希表", "数学", "组合数学", "枚举"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-the-count-of-good-integers/"
generated: "2026-12-05"
---

# 3272. 统计好整数的数目

> **难度**：困难　**主题**：哈希表 · 数学 · 组合数学 · 枚举　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-the-count-of-good-integers/)

## 一、题意与约束

给你两个 <strong>正</strong> 整数 `n` 和 `k` 。

如果一个整数 `x` 满足以下条件，那么它被称为 <strong>k</strong><strong>回文</strong> 整数 。

- `x` 是一个 回文整数 。

- `x` 能被 `k` 整除。

如果一个整数的数位重新排列后能得到一个 <strong>k 回文整数</strong> ，那么我们称这个整数为 <strong>好</strong>整数。比方说，`k = 2` ，那么 2020 可以重新排列得到 2002 ，2002 是一个 k 回文串，所以 2020 是一个好整数。而 1010 无法重新排列数位得到一个 k 回文整数。

请你返回 `n` 个数位的整数中，有多少个 <strong>好</strong> 整数。

<strong>注意</strong> ，任何整数在重新排列数位之前或者之后 <strong>都不能</strong> 有前导 0 。比方说 1010 不能重排列得到 101 。

<strong>示例 1：</strong>

<strong>输入：</strong>n = 3, k = 5

<strong>输出：</strong>27

<strong>解释：</strong>

部分好整数如下：

- 551 ，因为它可以重排列得到 515 。

- 525 ，因为它已经是一个 k 回文整数。

<strong>示例 2：</strong>

<strong>输入：</strong>n = 1, k = 4

<strong>输出：</strong>2

<strong>解释：</strong>

两个好整数分别是 4 和 8 。

<strong>示例 3：</strong>

<strong>输入：</strong>n = 5, k = 6

<strong>输出：</strong>2468

<strong>提示：</strong>

- `1 <= n <= 10`

- `1 <= k <= 9`

## 二、思考过程

先抓住题目的对象与目标：**统计好整数的数目**。它被标记为「哈希表、数学、组合数学、枚举」，难度为「困难」。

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
    def countGoodIntegers(self, n: int, k: int) -> int:
        import math
        half = (n + 1) // 2
        lo = 10 ** (half - 1)
        hi = 10 ** half
        seen = set()
        for h in range(lo, hi):
            sh = str(h)
            if n % 2 == 0:
                pal = sh + sh[::-1]
            else:
                pal = sh + sh[-2::-1]
            if int(pal) % k == 0:
                seen.add(tuple(sorted(pal)))
        fact = [math.factorial(i) for i in range(n + 1)]
        total = 0
        for tup in seen:
            cnt = {}
            for ch in tup:
                cnt[ch] = cnt.get(ch, 0) + 1
            ways = fact[n]
            for c in cnt.values():
                ways //= fact[c]
            z = cnt.get('0', 0)
            if z > 0:
                bad = fact[n - 1] // fact[z - 1]
                for ch, c in cnt.items():
                    if ch != '0':
                        bad //= fact[c]
                ways -= bad
            total += ways
        return total

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 9 行：`for h in range(lo, hi):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 34 行 `return total` |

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
    A["读题：统计好整数的数目"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

