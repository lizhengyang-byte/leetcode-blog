---
title: "3035. 回文字符串的最大数量"
problem_id: "3035"
slug: "maximum-palindromes-after-operations"
difficulty: "中等"
category: "哈希表"
tags: ["贪心", "数组", "哈希表", "字符串", "计数", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-palindromes-after-operations/"
generated: "2026-12-05"
---

# 3035. 回文字符串的最大数量

> **难度**：中等　**主题**：贪心 · 数组 · 哈希表 · 字符串 · 计数 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-palindromes-after-operations/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始的字符串数组 `words` ，数组的长度为 `n` ，且包含下标从 <strong>0</strong> 开始的若干字符串。

你可以执行以下操作 <strong>任意</strong>次数（<strong>包括零次</strong>）：

- 选择整数`i`、`j`、`x`和`y`，满足`0 <= i, j < n`，`0 <= x < words[i].length`，`0 <= y < words[j].length`，<strong>交换</strong>字符 `words[i][x]` 和 `words[j][y]` 。

返回一个整数，表示在执行一些操作后，`words` 中可以包含的回文串的 <strong>最大</strong>数量。

<strong>注意：</strong>在操作过程中，`i` 和 `j` 可以相等。

<strong>示例 1：</strong>

```
输入：words = ["abbb","ba","aa"]
输出：3
解释：在这个例子中，获得最多回文字符串的一种方式是：
选择 i = 0, j = 1, x = 0, y = 0，交换 words[0][0] 和 words[1][0] 。words 变成了 ["bbbb","aa","aa"] 。
words 中的所有字符串都是回文。
因此，可实现的回文字符串的最大数量是 3 。
```

<strong>示例 2：</strong>

```
输入：words = ["abc","ab"]
输出：2
解释：在这个例子中，获得最多回文字符串的一种方式是： 
选择 i = 0, j = 1, x = 1, y = 0，交换 words[0][1] 和 words[1][0] 。words 变成了 ["aac","bb"] 。
选择 i = 0, j = 0, x = 1, y = 2，交换 words[0][1] 和 words[0][2] 。words 变成了 ["aca","bb"] 。
两个字符串都是回文 。
因此，可实现的回文字符串的最大数量是 2。
```

<strong>示例 3：</strong>

```
输入：words = ["cd","ef","a"]
输出：1
解释：在这个例子中，没有必要执行任何操作。
words 中有一个回文 "a" 。
可以证明，在执行任何次数操作后，无法得到更多回文。
因此，答案是 1 。
```

<strong>提示：</strong>

- `1 <= words.length <= 1000`

- `1 <= words[i].length <= 100`

- `words[i]` 仅由小写英文字母组成。

## 二、思考过程

先抓住题目的对象与目标：**回文字符串的最大数量**。它被标记为「贪心、数组、哈希表、字符串」，难度为「中等」。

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
    def maxPalindromesAfterOperations(self, words: List[str]) -> int:
        c = Counter("".join(words))
        pairs = sum(v // 2 for v in c.values())
        ans = 0
        for L in sorted(len(w) for w in words):
            if pairs >= L // 2:
                pairs -= L // 2
                ans += 1
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 5 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 8 行：`pairs = sum(v // 2 for v in c.values())` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 14 行 `return ans` |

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
    A["读题：回文字符串的最大数量"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

