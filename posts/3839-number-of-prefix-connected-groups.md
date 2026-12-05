---
title: "3839. 前缀连接组的数目"
problem_id: "3839"
slug: "number-of-prefix-connected-groups"
difficulty: "中等"
category: "哈希表"
tags: ["数组", "哈希表", "字符串", "计数"]
language: "Python 3"
source: "https://leetcode.cn/problems/number-of-prefix-connected-groups/"
generated: "2026-12-05"
---

# 3839. 前缀连接组的数目

> **难度**：中等　**主题**：数组 · 哈希表 · 字符串 · 计数　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/number-of-prefix-connected-groups/)

## 一、题意与约束

给你一个字符串数组 `words` 和一个整数 `k`。

如果两个位于 <strong>不同下标</strong> 的单词 `a` 和 `b` 满足 `a[0..k-1] == b[0..k-1]`，则称它们是 <strong>前缀连接的</strong>。

一个 <strong>连接组</strong> 是指一组单词，其中每对单词都是前缀连接的。

返回从给定的单词中形成包含 <strong>至少</strong> 两个单词的 <strong>连接组数目</strong>。

<strong>注意：</strong>

- 长度小于 `k` 的单词不能加入任何组，应被忽略。

- 重复的字符串被视为不同的单词。

- 字符串的 <strong>前缀</strong> 是指从字符串开头开始并延伸到其中任意位置的子字符串。

<strong>示例 1：</strong>

<strong>输入：</strong> words = ["apple","apply","banana","bandit"], k = 2

<strong>输出：</strong> 2

<strong>解释：</strong>

共享相同前 `k = 2` 个字母的单词被分为一组：

- `words[0] = "apple"` 和 `words[1] = "apply"` 共享前缀 `"ap"`。

- `words[2] = "banana"` 和 `words[3] = "bandit"` 共享前缀 `"ba"`。

因此，共有 2 个连接组，每个组至少包含两个单词。

<strong>示例 2：</strong>

<strong>输入：</strong> words = ["car","cat","cartoon"], k = 3

<strong>输出：</strong> 1

<strong>解释：</strong>

根据长度为 `k = 3` 的前缀对单词进行评估：

- `words[0] = "car"` 和 `words[2] = "cartoon"` 共享前缀 `"car"`。

- `words[1] = "cat"` 不与任何其他单词共享长度为 3 的前缀。

因此，共有 1 个连接组。

<strong>示例 3：</strong>

<strong>输入：</strong> words = ["bat","dog","dog","doggy","bat"], k = 3

<strong>输出：</strong> 2

<strong>解释：</strong>

根据长度为 `k = 3` 的前缀对单词进行评估：

- `words[0] = "bat"` 和 `words[4] = "bat"` 形成一个组。

- `words[1] = "dog"`，`words[2] = "dog"` 和 `words[3] = "doggy"` 共享前缀 `"dog"`。

因此，共有 2 个连接组，每个组至少包含两个单词。

<strong>提示：</strong>

- `1 <= words.length <= 5000`

- `1 <= words[i].length <= 100`

- `1 <= k <= 100`

- `words` 中的所有字符串均由小写英文字母组成。

## 二、思考过程

先抓住题目的对象与目标：**前缀连接组的数目**。它被标记为「数组、哈希表、字符串、计数」，难度为「中等」。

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
    def prefixConnected(self, words: List[str], k: int) -> int:
        c = Counter()
        for w in words:
            if len(w) >= k:
                c[w[:k]] += 1
        return sum(1 for v in c.values() if v >= 2)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 7 行：`for w in words:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 10 行 `return sum(1 for v in c.values() if v >= 2)` |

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
    A["读题：前缀连接组的数目"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

