---
title: "2842. 统计一个字符串的 k 子序列美丽值最大的数目"
problem_id: "2842"
slug: "count-k-subsequences-of-a-string-with-maximum-beauty"
difficulty: "困难"
category: "哈希表"
tags: ["贪心", "哈希表", "数学", "字符串", "组合数学", "排序", "费马小定理"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-k-subsequences-of-a-string-with-maximum-beauty/"
generated: "2026-12-05"
---

# 2842. 统计一个字符串的 k 子序列美丽值最大的数目

> **难度**：困难　**主题**：贪心 · 哈希表 · 数学 · 字符串 · 组合数学 · 排序 · 费马小定理　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-k-subsequences-of-a-string-with-maximum-beauty/)

## 一、题意与约束

给你一个字符串 `s` 和一个整数 `k` 。

<strong>k 子序列</strong>指的是 `s` 的一个长度为 `k` 的 <strong>子序列</strong> ，且所有字符都是 <strong>唯一</strong> 的，也就是说每个字符在子序列里只出现过一次。

定义 `f(c)` 为字符 `c` 在 `s` 中出现的次数。

k 子序列的 <strong>美丽值</strong> 定义为这个子序列中每一个字符 `c` 的 `f(c)` 之 <strong>和</strong> 。

比方说，`s = "abbbdd"` 和 `k = 2` ，我们有：

- `f('a') = 1`, `f('b') = 3`, `f('d') = 2`

- `s` 的部分 k 子序列为：

- `"abbbdd"` -> `"ab"` ，美丽值为 `f('a') + f('b') = 4`

- `"abbbdd"` -> `"ad"` ，美丽值为 `f('a') + f('d') = 3`

- `"abbbdd"` -> `"bd"` ，美丽值为 `f('b') + f('d') = 5`

请你返回一个整数，表示所有 <strong>k 子序列</strong>里面 <strong>美丽值</strong>是 <strong>最大值</strong> 的子序列数目。由于答案可能很大，将结果对 `10⁹+ 7` 取余后返回。

一个字符串的子序列指的是从原字符串里面删除一些字符（也可能一个字符也不删除），不改变剩下字符顺序连接得到的新字符串。

<strong>注意：</strong>

- `f(c)` 指的是字符 `c` 在字符串 `s` 的出现次数，不是在 k 子序列里的出现次数。

- 两个 k 子序列如果有任何一个字符在原字符串中的下标不同，则它们是两个不同的子序列。所以两个不同的 k 子序列可能产生相同的字符串。

<strong>示例 1：</strong>

```
输入：s = "bcca", k = 2
输出：4
解释：s 中我们有 f('a') = 1 ，f('b') = 1 和 f('c') = 2 。
s 的 k 子序列为：
bcca ，美丽值为 f('b') + f('c') = 3
bcca ，美丽值为 f('b') + f('c') = 3
bcca ，美丽值为 f('b') + f('a') = 2
bcca ，美丽值为 f('c') + f('a') = 3
bcca ，美丽值为 f('c') + f('a') = 3
总共有 4 个 k 子序列美丽值为最大值 3 。
所以答案为 4 。
```

<strong>示例 2：</strong>

```
输入：s = "abbcd", k = 4
输出：2
解释：s 中我们有 f('a') = 1 ，f('b') = 2 ，f('c') = 1 和 f('d') = 1 。
s 的 k 子序列为：
abbcd ，美丽值为 f('a') + f('b') + f('c') + f('d') = 5
abbcd ，美丽值为 f('a') + f('b') + f('c') + f('d') = 5 
总共有 2 个 k 子序列美丽值为最大值 5 。
所以答案为 2 。
```

<strong>提示：</strong>

- `1 <= s.length <= 2 * 10⁵`

- `1 <= k <= s.length`

- `s` 只包含小写英文字母。

## 二、思考过程

先抓住题目的对象与目标：**统计一个字符串的 k 子序列美丽值最大的数目**。它被标记为「贪心、哈希表、数学、字符串」，难度为「困难」。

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
    def countKSubsequencesWithMaxBeauty(self, s: str, k: int) -> int:
        MOD = 10 ** 9 + 7
        from collections import Counter
        freq = Counter(s)
        if len(freq) < k:
            return 0
        vals = sorted(freq.values(), reverse=True)
        fk = vals[k - 1]
        a = sum(1 for v in vals if v > fk)
        b = sum(1 for v in vals if v == fk)
        need = k - a
        # born
        comb = 1
        for i in range(need):
            comb = comb * (b - i) // (i + 1)
        comb %= MOD
        res = comb
        for i in range(a):
            res = res * vals[i] % MOD
        res = res * pow(fk, need, MOD) % MOD
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 11 行：`a = sum(1 for v in vals if v > fk)` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 8 行 `return 0`；第 23 行 `return res` |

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
    A["读题：统计一个字符串的 k 子序列美丽值最大的数目"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

