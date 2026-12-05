---
title: "3805. 统计凯撒加密对数目"
problem_id: "3805"
slug: "count-caesar-cipher-pairs"
difficulty: "中等"
category: "哈希表"
tags: ["数组", "哈希表", "数学", "字符串", "计数"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-caesar-cipher-pairs/"
generated: "2026-12-05"
---

# 3805. 统计凯撒加密对数目

> **难度**：中等　**主题**：数组 · 哈希表 · 数学 · 字符串 · 计数　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-caesar-cipher-pairs/)

## 一、题意与约束

给你一个由 `n` 个字符串组成的数组 `words`。每个字符串的长度均为 `m` 且仅包含小写英文字母。

如果我们可以通过执行以下操作任意次数（可能为零次）使得两个字符串 `s` 和 `t` 变得 <strong>相等</strong>，则称这两个字符串是 <strong>相似</strong> 的。

- 选择 `s` 或 `t` 。

- 将所选字符串中的 <strong>每个</strong> 字母替换为字母表中的下一个字母（循环替换）。`'z'` 之后的下一个字母是 `'a'`。

计算满足以下条件的下标对 `(i, j)` 的数量：

- `i < j`

- `words[i]` 和 `words[j]` 是 <strong>相似</strong> 的。

返回一个整数，表示此类下标对的数量。

<strong>示例 1：</strong>

<strong>输入：</strong> words = ["fusion","layout"]

<strong>输出：</strong> 1

<strong>解释：</strong>

`words[0] = "fusion"` 和 `words[1] = "layout"` 是相似的，因为我们可以对 `"fusion"` 执行 6 次操作。字符串 `"fusion"` 的变化如下。

- `"fusion"`

- `"gvtjpo"`

- `"hwukqp"`

- `"ixvlrq"`

- `"jywmsr"`

- `"kzxnts"`

- `"layout"`

<strong>示例 2：</strong>

<strong>输入：</strong> words = ["ab","aa","za","aa"]

<strong>输出：</strong> 2

<strong>解释：</strong>

`words[0] = "ab"` 和 `words[2] = "za"` 是相似的。`words[1] = "aa"` 和 `words[3] = "aa"` 是相似的。

<strong>提示：</strong>

- `1 <= n == words.length <= 10⁵`

- `1 <= m == words[i].length <= 10⁵`

- `1 <= n * m <= 10⁵`

- `words[i]` 仅由小写英文字母组成。

## 二、思考过程

先抓住题目的对象与目标：**统计凯撒加密对数目**。它被标记为「数组、哈希表、数学、字符串」，难度为「中等」。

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
from typing import List
from collections import Counter

class Solution:
    def countPairs(self, words: List[str]) -> int:
        def norm(w: str):
            f = ord(w[0]) - 97
            return tuple((ord(c) - 97 - f) % 26 for c in w)
        c = Counter(norm(w) for w in words)
        return sum(v * (v - 1) // 2 for v in c.values())

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 8 行：`return tuple((ord(c) - 97 - f) % 26 for c in w)` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 8 行 `return tuple((ord(c) - 97 - f) % 26 for c in w)`；第 10 行 `return sum(v * (v - 1) // 2 for v in c.values())` |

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
    A["读题：统计凯撒加密对数目"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

