---
title: "3926. 有效单词计数"
problem_id: "3926"
slug: "count-valid-word-occurrences"
difficulty: "中等"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/count-valid-word-occurrences/"
generated: "2026-12-05"
---

# 3926. 有效单词计数

> **难度**：中等　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-valid-word-occurrences/)

## 一、题意与约束

给你一个字符串数组 `chunks`。按顺序将这些字符串拼接起来，形成一个字符串 `s`。

另给定一个字符串数组 `queries`。

<strong>单词</strong>定义为 `s` 的一个 <strong>子串</strong>，并满足：

- 由小写英文字母（`'a'` 到 `'z'`）组成；

- 可以包含连字符（`'-'`），但仅当每个连字符两侧都被小写英文字母包围时才允许；

- 它不是某个同样满足上述条件更长子串的一部分。

任何不是小写英文字母或合法连字符的字符都会作为分隔符。

返回一个整数数组 `ans`，其中 `ans[i]` 表示 `queries[i]` 作为单词在 `s` 中出现的次数。

<strong>子串</strong>是字符串中一个连续的 <strong>非空</strong> 字符序列。

<strong>示例 1：</strong>

<strong>输入：</strong> chunks = ["hello wor","ld hello"], queries = ["hello","world","wor"]

<strong>输出：</strong> [2,1,0]

<strong>解释：</strong>

- 将 `chunks` 中的所有字符串拼接后，得到 `s = "hello world hello"`。

- `s` 中的有效单词为 `"hello"`（出现两次）和 `"world"`（出现一次）。

- 因此，`ans = [2, 1, 0]`。

<strong>示例 2：</strong>

<strong>输入：</strong> chunks = ["a--b a-","-c"], queries = ["a","b","c"]

<strong>输出：</strong> [2,1,1]

<strong>解释：</strong>

- 将 `chunks` 中的所有字符串拼接后，得到 `s = "a--b a--c"`。

- `s` 中的有效单词为 `"a"`（出现两次）、`"b"`（出现一次）和 `"c"`（出现一次）。

- 因此，`ans = [2, 1, 1]`。

<strong>示例 3：</strong>

<strong>输入：</strong> chunks = ["hello"], queries = ["hello","ell"]

<strong>输出：</strong> [1,0]

<strong>解释：</strong>

- `s` 中唯一的有效单词是 `"hello"`，出现一次。

- 因此，`ans = [1, 0]`。

<strong>提示：</strong>

- `1 <= chunks.length <= 10⁵`

- `1 <= chunks[i].length <= 10⁵`

- `chunks[i]` 可以由小写英文字母、空格和连字符组成。

- 所有 `chunks` 中字符串的总长度不超过 `10⁵`

- `1 <= queries.length <= 10⁵`

- `1 <= queries[i].length <= 10⁵`

- `queries[i]` 是一个有效单词

- 所有 `queries` 中字符串的总长度不超过 `10⁵`

## 二、思考过程

先抓住题目的对象与目标：**有效单词计数**。它被标记为「基础算法」，难度为「中等」。

第一层思考：先把输入、输出与约束形式化，再寻找可复用的子结构；用不变量约束每一步，最后检查边界与复杂度。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **综合算法**。形式化建模如下：

将问题抽象为状态空间 $(X,\to)$，解是一条从初始状态到目标状态的路径。若状态数为 $N$、平均分支为 $b$，朴素搜索代价约为 $O(b^d)$；利用记忆化或单调性可把已计算状态折叠为 $O(N)$。

![综合算法结构示意图](../assets/diagrams/general.svg)

*图：四步框架：形式化、建模、求解、验证。*

## 四、算法设计

1. 形式化输入输出
2. 选择状态表示
3. 迭代或递归求解
4. 验证边界

## 五、代码实现

```python3
import re
from typing import List
from collections import Counter

class Solution:
    def countWordOccurrences(self, chunks: List[str], queries: List[str]) -> List[int]:
        s = "".join(chunks)
        words = re.findall(r"[a-z]+(?:-[a-z]+)*", s)
        cnt = Counter(words)
        return [cnt[q] for q in queries]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 5 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 10 行：`return [cnt[q] for q in queries]` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 10 行 `return [cnt[q] for q in queries]` |

代码的骨架是“维护 综合算法 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对状态数或递归深度归纳：初始状态正确；每次转移只依赖已证明正确的状态，终止时得到目标解。

## 八、复杂度分析

- **时间**：O(n)（线性扫描）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 输入为空
- 答案不存在
- 极端数据规模

## 十、算法地图

```mermaid
flowchart LR
    A["读题：有效单词计数"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

