---
title: "3720. 大于目标字符串的最小字典序排列"
problem_id: "3720"
slug: "lexicographically-smallest-permutation-greater-than-target"
difficulty: "中等"
category: "哈希表"
tags: ["贪心", "哈希表", "字符串", "计数", "枚举"]
language: "Python 3"
source: "https://leetcode.cn/problems/lexicographically-smallest-permutation-greater-than-target/"
generated: "2026-12-05"
---

# 3720. 大于目标字符串的最小字典序排列

> **难度**：中等　**主题**：贪心 · 哈希表 · 字符串 · 计数 · 枚举　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/lexicographically-smallest-permutation-greater-than-target/)

## 一、题意与约束

给你两个长度均为 `n` 且仅由小写英文字母组成的字符串 `s` 和 `target`。

返回 `s` 的 <strong>字典序最小的排列</strong>，要求该排列 <strong>严格</strong>大于 `target`。如果 `s` 不存在任何字典序严格大于 `target` 的排列，则返回一个空字符串。

如果两个长度相同的字符串 `a` 和 `b` 在它们首次出现不同字符的位置上，字符串 `a` 对应的字母在字母表中出现在 `b` 对应字母的 <strong>后面</strong>，则字符串 `a` <strong>字典序严格大于</strong>字符串 `b`。

<strong>排列</strong>是字符串中所有字符的一种重新排列。

<strong>示例 1:</strong>

<strong>输入:</strong> s = "abc", target = "bba"

<strong>输出:</strong> "bca"

<strong>解释:</strong>

- `s` 的排列（按字典序）有 `"abc"`, `"acb"`, `"bac"`, `"bca"`, `"cab"` 和 `"cba"`。

- 字典序严格大于 `target` 的最小排列是 `"bca"`。

<strong>示例 2:</strong>

<strong>输入:</strong> s = "leet", target = "code"

<strong>输出:</strong> "eelt"

<strong>解释:</strong>

- `s` 的排列（按字典序）有 `"eelt"` ，`"eetl"` ，`"elet"` ，`"elte"` ，`"etel"` ，`"etle"` ，`"leet"` ，`"lete"` ，`"ltee"` ，`"teel"` ，`"tele"` 和 `"tlee"`。

- 字典序严格大于 `target` 的最小排列是 `"eelt"`。

<strong>示例 3:</strong>

<strong>输入:</strong> s = "baba", target = "bbaa"

<strong>输出:</strong> ""

<strong>解释:</strong>

- `s` 的排列（按字典序）有 `"aabb"` ，`"abab"` ，`"abba"` ，`"baab"` ，`"baba"` 和 `"bbaa"`。

- 其中没有一个排列的字典序严格大于 `target`。因此，答案是 `""`。

<strong>提示:</strong>

- `1 <= s.length == target.length <= 300`

- `s` 和 `target` 仅由小写英文字母组成。

## 二、思考过程

先抓住题目的对象与目标：**大于目标字符串的最小字典序排列**。它被标记为「贪心、哈希表、字符串、计数」，难度为「中等」。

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
from collections import Counter

class Solution:
    def lexGreaterPermutation(self, s: str, target: str) -> str:
        cnt = Counter(s)

        def dfs(i: int):
            if i == len(s):
                return None
            for c in sorted(ch for ch in cnt if cnt[ch] > 0):
                if c < target[i]:
                    continue
                cnt[c] -= 1
                if c == target[i]:
                    sub = dfs(i + 1)
                    if sub is not None:
                        return [c] + sub
                else:
                    rest = sorted(cnt.elements())
                    return [c] + rest
                cnt[c] += 1
            return None

        ans = dfs(0)
        return ''.join(ans) if ans else ''

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 10 行：`for c in sorted(ch for ch in cnt if cnt[ch] > 0):` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 搜索函数展开状态空间 |
| 返回 | 第 9 行 `return None`；第 17 行 `return [c] + sub` |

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
    A["读题：大于目标字符串的最小字典序排列"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

