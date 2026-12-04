---
title: "3913. 按频率对元音排序"
problem_id: "3913"
slug: "sort-vowels-by-frequency"
difficulty: "中等"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/sort-vowels-by-frequency/"
generated: "2026-12-04"
---

# 3913. 按频率对元音排序

> **难度**：中等　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/sort-vowels-by-frequency/)

## 一、题意与约束

给你一个由小写英文字母组成的字符串 `s`。

仅重新排列字符串中的<strong>元音字母</strong>，使它们按照出现频率的 <strong>非递增</strong>顺序排列。

如果多个元音字母的 <strong>出现频率</strong>相同，则按照它们在 `s` 中 <strong>首次出现</strong>的位置排序。

返回修改后的字符串。

元音字母为 `'a'`、`'e'`、`'i'`、`'o'` 和 `'u'`。

字母的 <strong>出现频率</strong>是指它在字符串中出现的次数。

<strong>示例 1：</strong>

<strong>输入：</strong> s = "leetcode"

<strong>输出：</strong> "leetcedo"

<strong>解释：</strong>

- 字符串中的元音字母为 `['e', 'e', 'o', 'e']`，其出现频率为：`e = 3`，`o = 1`。

- 按出现频率非递增排序后，再放回原来的元音位置，得到 `"leetcedo"`。

<strong>示例 2：</strong>

<strong>输入：</strong> s = "aeiaaioooa"

<strong>输出：</strong> "aaaaoooiie"

<strong>解释：</strong>

- 字符串中的元音字母为 `['a', 'e', 'i', 'a', 'a', 'i', 'o', 'o', 'o', 'a']`，其出现频率为：`a = 4`，`o = 3`，`i = 2`，`e = 1`。

- 按出现频率非递增排序后，再放回原来的元音位置，得到 `"aaaaoooiie"`。

<strong>示例 3：</strong>

<strong>输入：</strong> s = "baeiou"

<strong>输出：</strong> "baeiou"

<strong>解释：</strong>

- 每个元音字母都恰好出现一次，因此它们的出现频率相同。

- 所以它们会按照首次出现的位置保持相对顺序，字符串保持不变。

<strong>提示：</strong>

- `1 <= s.length <= 10⁵`

- `s` 由小写英文字母组成

## 二、思考过程

先抓住题目的对象与目标：**按频率对元音排序**。它被标记为「基础算法」，难度为「中等」。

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
from collections import Counter

class Solution:
    def sortVowels(self, s: str) -> str:
        vow = set("aeiou")
        pos = [i for i, ch in enumerate(s) if ch in vow]
        cnt = Counter(s[i] for i in pos)
        first = {}
        for i in pos:
            if s[i] not in first:
                first[s[i]] = i
        vs = sorted((s[i] for i in pos), key=lambda c: (-cnt[c], first[c]))
        arr = list(s)
        for i, c in zip(pos, vs):
            arr[i] = c
        return "".join(arr)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 6 行：`pos = [i for i, ch in enumerate(s) if ch in vow]` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 16 行 `return "".join(arr)` |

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
    A["读题：按频率对元音排序"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

