---
title: "3714. 最长的平衡子串 II"
problem_id: "3714"
slug: "longest-balanced-substring-ii"
difficulty: "中等"
category: "哈希表"
tags: ["哈希表", "字符串", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/longest-balanced-substring-ii/"
generated: "2026-12-05"
---

# 3714. 最长的平衡子串 II

> **难度**：中等　**主题**：哈希表 · 字符串 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/longest-balanced-substring-ii/)

## 一、题意与约束

给你一个只包含字符 `'a'`、`'b'` 和 `'c'` 的字符串 `s`。

如果一个 <strong>子串</strong> 中所有 <strong>不同</strong> 字符出现的次数都 <strong>相同</strong>，则称该子串为 <strong>平衡</strong> 子串。

请返回 `s` 的 <strong>最长平衡子串</strong>的 <strong>长度</strong>。

<strong>子串</strong> 是字符串中连续的、<strong>非空</strong> 的字符序列。

<strong>示例 1：</strong>

<strong>输入：</strong> s = "abbac"

<strong>输出：</strong> 4

<strong>解释：</strong>

最长的平衡子串是 `"abba"`，因为不同字符 `'a'` 和 `'b'` 都恰好出现了 2 次。

<strong>示例 2：</strong>

<strong>输入：</strong> s = "aabcc"

<strong>输出：</strong> 3

<strong>解释：</strong>

最长的平衡子串是 `"abc"`，因为不同字符 `'a'`、`'b'` 和 `'c'` 都恰好出现了 1 次。

<strong>示例 3：</strong>

<strong>输入：</strong> s = "aba"

<strong>输出：</strong> 2

<strong>解释：</strong>

最长的平衡子串之一是 `"ab"`，因为不同字符 `'a'` 和 `'b'` 都恰好出现了 1 次。另一个最长的平衡子串是 `"ba"`。

<strong>提示：</strong>

- `1 <= s.length <= 10⁵`

- `s` 仅包含字符 `'a'`、`'b'` 和 `'c'`。

## 二、思考过程

先抓住题目的对象与目标：**最长的平衡子串 II**。它被标记为「哈希表、字符串、前缀和」，难度为「中等」。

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
    def longestBalanced(self, s: str) -> int:
        n = len(s)
        best = 1
        run = 1
        for i in range(1, n):
            if s[i] == s[i - 1]:
                run += 1
                best = max(best, run)
            else:
                run = 1
        first = {(0, 0): 0}
        ca = cb = cc = 0
        for i, ch in enumerate(s, 1):
            if ch == 'a':
                ca += 1
            elif ch == 'b':
                cb += 1
            else:
                cc += 1
            key = (ca - cb, ca - cc)
            if key in first:
                best = max(best, i - first[key])
            else:
                first.setdefault(key, i)
        for absent in 'abc':
            y = [x for x in 'abc' if x != absent][0]
            diff = 0
            first = {0: 0}
            for i, ch in enumerate(s, 1):
                if ch == absent:
                    diff = 0
                    first = {0: i}
                    continue
                diff += 1 if ch == y else -1
                if diff in first:
                    best = max(best, i - first[diff])
                else:
                    first.setdefault(diff, i)
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 6 行：`for i in range(1, n):` |
| 分支 | 12 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 40 行 `return best` |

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
    A["读题：最长的平衡子串 II"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

