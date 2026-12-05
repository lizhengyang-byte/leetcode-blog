---
title: "2531. 使字符串中不同字符的数目相等"
problem_id: "2531"
slug: "make-number-of-distinct-characters-equal"
difficulty: "中等"
category: "哈希表"
tags: ["哈希表", "字符串", "计数"]
language: "Python 3"
source: "https://leetcode.cn/problems/make-number-of-distinct-characters-equal/"
generated: "2026-12-05"
---

# 2531. 使字符串中不同字符的数目相等

> **难度**：中等　**主题**：哈希表 · 字符串 · 计数　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/make-number-of-distinct-characters-equal/)

## 一、题意与约束

给你两个下标从 <strong>0</strong> 开始的字符串 `word1` 和 `word2` 。

一次 <strong>移动</strong> 由以下两个步骤组成：

- 选中两个下标 `i` 和 `j` ，分别满足 `0 <= i < word1.length` 和 `0 <= j < word2.length` ，

- 交换 `word1[i]` 和 `word2[j]` 。

如果可以通过 <strong>恰好一次</strong> 移动，使 `word1` 和 `word2` 中不同字符的数目相等，则返回 `true` ；否则，返回 `false` 。

<strong>示例 1：</strong>

```
输入：word1 = "ac", word2 = "b"
输出：false
解释：交换任何一组下标都会导致第一个字符串中有 2 个不同的字符，而在第二个字符串中只有 1 个不同字符。
```

<strong>示例 2：</strong>

```
输入：word1 = "abcc", word2 = "aab"
输出：true
解释：交换第一个字符串的下标 2 和第二个字符串的下标 0 。之后得到 word1 = "abac" 和 word2 = "cab" ，各有 3 个不同字符。
```

<strong>示例 3：</strong>

```
输入：word1 = "abcde", word2 = "fghij"
输出：true
解释：无论交换哪一组下标，两个字符串中都会有 5 个不同字符。
```

<strong>提示：</strong>

- `1 <= word1.length, word2.length <= 10⁵`

- `word1` 和 `word2` 仅由小写英文字母组成。

## 二、思考过程

先抓住题目的对象与目标：**使字符串中不同字符的数目相等**。它被标记为「哈希表、字符串、计数」，难度为「中等」。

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
    def isItPossible(self, word1: str, word2: str) -> bool:
        c1 = Counter(word1)
        c2 = Counter(word2)
        for a in c1:
            for b in c2:
                if a == b:
                    if len(c1) == len(c2):
                        return True
                    continue
                d1 = len(c1)
                d2 = len(c2)
                if c1[a] == 1:
                    d1 -= 1
                if b not in c1:
                    d1 += 1
                if c2[b] == 1:
                    d2 -= 1
                if a not in c2:
                    d2 += 1
                if d1 == d2:
                    return True
        return False

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 7 行：`for a in c1:` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 11 行 `return True`；第 24 行 `return True` |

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
    A["读题：使字符串中不同字符的数目相等"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

