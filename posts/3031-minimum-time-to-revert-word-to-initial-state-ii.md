---
title: "3031. 将单词恢复初始状态所需的最短时间 II"
problem_id: "3031"
slug: "minimum-time-to-revert-word-to-initial-state-ii"
difficulty: "困难"
category: "哈希表"
tags: ["字符串", "String Matching", "哈希函数", "滚动哈希"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-time-to-revert-word-to-initial-state-ii/"
generated: "2026-12-05"
---

# 3031. 将单词恢复初始状态所需的最短时间 II

> **难度**：困难　**主题**：字符串 · String Matching · 哈希函数 · 滚动哈希　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-time-to-revert-word-to-initial-state-ii/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始的字符串 `word` 和一个整数 `k` 。

在每一秒，你必须执行以下操作：

- 移除 `word` 的前 `k` 个字符。

- 在 `word` 的末尾添加 `k` 个任意字符。

<strong>注意</strong>添加的字符不必和移除的字符相同。但是，必须在每一秒钟都执行 <strong>两种</strong>操作。

返回将 `word` 恢复到其 <strong>初始</strong>状态所需的 <strong>最短</strong>时间（该时间必须大于零）。

<strong>示例 1：</strong>

```
输入：word = "abacaba", k = 3
输出：2
解释：
第 1 秒，移除 word 的前缀 "aba"，并在末尾添加 "bac" 。因此，word 变为 "cababac"。
第 2 秒，移除 word 的前缀 "cab"，并在末尾添加 "aba" 。因此，word 变为 "abacaba" 并恢复到始状态。
可以证明，2 秒是 word 恢复到其初始状态所需的最短时间。
```

<strong>示例 2：</strong>

```
输入：word = "abacaba", k = 4
输出：1
解释：
第 1 秒，移除 word 的前缀 "abac"，并在末尾添加 "caba" 。因此，word 变为 "abacaba" 并恢复到初始状态。
可以证明，1 秒是 word 恢复到其初始状态所需的最短时间。
```

<strong>示例 3：</strong>

```
输入：word = "abcbabcd", k = 2
输出：4
解释：
每一秒，我们都移除 word 的前 2 个字符，并在 word 末尾添加相同的字符。
4 秒后，word 变为 "abcbabcd" 并恢复到初始状态。
可以证明，4 秒是 word 恢复到其初始状态所需的最短时间。
```

<strong>提示：</strong>

- `1 <= word.length <= 10⁶`

- `1 <= k <= word.length`

- `word`仅由小写英文字母组成。

## 二、思考过程

先抓住题目的对象与目标：**将单词恢复初始状态所需的最短时间 II**。它被标记为「字符串、String Matching、哈希函数、滚动哈希」，难度为「困难」。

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
    def minimumTimeToInitialState(self, word: str, k: int) -> int:
        n = len(word)
        pi = [0] * n
        for i in range(1, n):
            j = pi[i - 1]
            while j and word[i] != word[j]:
                j = pi[j - 1]
            if word[i] == word[j]:
                j += 1
            pi[i] = j
        borders = {0}
        b = pi[n - 1]
        while b:
            borders.add(b)
            b = pi[b - 1]
        best = (n + k - 1) // k
        t = 1
        while t * k <= n:
            if (n - t * k) in borders:
                best = t
                break
            t += 1
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 6 行：`for i in range(1, n):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 25 行 `return best` |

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
    A["读题：将单词恢复初始状态所需的最短时间 II"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

