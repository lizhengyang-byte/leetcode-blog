---
title: "3085. 成为 K 特殊字符串需要删除的最少字符数"
problem_id: "3085"
slug: "minimum-deletions-to-make-string-k-special"
difficulty: "中等"
category: "哈希表"
tags: ["贪心", "哈希表", "字符串", "计数", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-deletions-to-make-string-k-special/"
generated: "2026-12-05"
---

# 3085. 成为 K 特殊字符串需要删除的最少字符数

> **难度**：中等　**主题**：贪心 · 哈希表 · 字符串 · 计数 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-deletions-to-make-string-k-special/)

## 一、题意与约束

给你一个字符串 `word` 和一个整数 `k`。

如果 `|freq(word[i]) - freq(word[j])| <= k` 对于字符串中所有下标 `i` 和 `j` 都成立，则认为 `word` 是 <strong>k 特殊字符串</strong>。

此处，`freq(x)` 表示字符 `x` 在 `word` 中的出现频率，而 `|y|` 表示 `y` 的绝对值。

返回使 `word` 成为 <strong>k 特殊字符串</strong> 需要删除的字符的最小数量。

<strong>示例 1：</strong>

<strong>输入：</strong>word = "aabcaba", k = 0

<strong>输出：</strong>3

<strong>解释：</strong>可以删除 `2` 个 `"a"` 和 `1` 个 `"c"` 使 `word` 成为 `0` 特殊字符串。`word` 变为 `"baba"`，此时 `freq('a') == freq('b') == 2`。

<strong>示例 2：</strong>

<strong>输入：</strong>word = "dabdcbdcdcd", k = 2

<strong>输出：</strong>2

<strong>解释：</strong>可以删除 `1` 个 `"a"` 和 `1` 个 `"d"` 使 `word` 成为 `2` 特殊字符串。`word` 变为 `"bdcbdcdcd"`，此时 `freq('b') == 2`，`freq('c') == 3`，`freq('d') == 4`。

<strong>示例 3：</strong>

<strong>输入：</strong>word = "aaabaaa", k = 2

<strong>输出：</strong>1

<strong>解释：</strong>可以删除<strong></strong>1 个 `"b"` 使 `word` 成为 `2`特殊字符串。因此，`word` 变为 `"aaaaaa"`，此时每个字母的频率都是 `6`。

<strong>提示：</strong>

- `1 <= word.length <= 10⁵`

- `0 <= k <= 10⁵`

- `word` 仅由小写英文字母组成。

## 二、思考过程

先抓住题目的对象与目标：**成为 K 特殊字符串需要删除的最少字符数**。它被标记为「贪心、哈希表、字符串、计数」，难度为「中等」。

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
from typing import List


class Solution:
    def minimumDeletions(self, word: str, k: int) -> int:
        freq = sorted(Counter(word).values())
        total = len(word)
        ans = total
        for low in freq:
            keep = 0
            for f in freq:
                if f >= low:
                    keep += min(f, low + k)
            ans = min(ans, total - keep)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 5 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 10 行：`for low in freq:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 16 行 `return ans` |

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
    A["读题：成为 K 特殊字符串需要删除的最少字符数"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

