---
title: "3076. 数组中的最短非公共子字符串"
problem_id: "3076"
slug: "shortest-uncommon-substring-in-an-array"
difficulty: "中等"
category: "哈希表"
tags: ["字典树", "数组", "哈希表", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/shortest-uncommon-substring-in-an-array/"
generated: "2026-12-05"
---

# 3076. 数组中的最短非公共子字符串

> **难度**：中等　**主题**：字典树 · 数组 · 哈希表 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/shortest-uncommon-substring-in-an-array/)

## 一、题意与约束

给你一个数组 `arr` ，数组中有 `n` 个 <strong>非空</strong> 字符串。

请你求出一个长度为 `n` 的字符串数组 `answer` ，满足：

- `answer[i]` 是 `arr[i]` <strong>最短</strong> 的子字符串，且它不是 `arr` 中其他任何字符串的子字符串。如果有多个这样的子字符串存在，`answer[i]` 应该是它们中字典序最小的一个。如果不存在这样的子字符串，`answer[i]` 为空字符串。

请你返回数组<em></em>`answer` 。

<strong>示例 1：</strong>

```
输入：arr = ["cab","ad","bad","c"]
输出：["ab","","ba",""]
解释：求解过程如下：
- 对于字符串 "cab" ，最短没有在其他字符串中出现过的子字符串是 "ca" 或者 "ab" ，我们选择字典序更小的子字符串，也就是 "ab" 。
- 对于字符串 "ad" ，不存在没有在其他字符串中出现过的子字符串。
- 对于字符串 "bad" ，最短没有在其他字符串中出现过的子字符串是 "ba" 。
- 对于字符串 "c" ，不存在没有在其他字符串中出现过的子字符串。
```

<strong>示例 2：</strong>

```
输入：arr = ["abc","bcd","abcd"]
输出：["","","abcd"]
解释：求解过程如下：
- 对于字符串 "abc" ，不存在没有在其他字符串中出现过的子字符串。
- 对于字符串 "bcd" ，不存在没有在其他字符串中出现过的子字符串。
- 对于字符串 "abcd" ，最短没有在其他字符串中出现过的子字符串是 "abcd" 。
```

<strong>提示：</strong>

- `n == arr.length`

- `2 <= n <= 100`

- `1 <= arr[i].length <= 20`

- `arr[i]` 只包含小写英文字母。

## 二、思考过程

先抓住题目的对象与目标：**数组中的最短非公共子字符串**。它被标记为「字典树、数组、哈希表、字符串」，难度为「中等」。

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
from collections import defaultdict
from typing import List


class Solution:
    def shortestSubstrings(self, arr: List[str]) -> List[str]:
        owners = defaultdict(set)
        for idx, w in enumerate(arr):
            seen = set()
            L = len(w)
            for i in range(L):
                for j in range(i + 1, L + 1):
                    seen.add(w[i:j])
            for sub in seen:
                owners[sub].add(idx)
        res = []
        for idx, w in enumerate(arr):
            best = None
            L = len(w)
            for length in range(1, L + 1):
                cands = []
                for i in range(L - length + 1):
                    sub = w[i:i + length]
                    if owners[sub] == {idx}:
                        cands.append(sub)
                if cands:
                    best = min(cands)
                    break
            res.append(best if best else "")
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 5 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 8 行：`for idx, w in enumerate(arr):` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 30 行 `return res` |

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
    A["读题：数组中的最短非公共子字符串"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

