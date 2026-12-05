---
title: "3598. 相邻字符串之间的最长公共前缀"
problem_id: "3598"
slug: "longest-common-prefix-between-adjacent-strings-after-removals"
difficulty: "中等"
category: "字符串"
tags: ["数组", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/longest-common-prefix-between-adjacent-strings-after-removals/"
generated: "2026-12-05"
---

# 3598. 相邻字符串之间的最长公共前缀

> **难度**：中等　**主题**：数组 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/longest-common-prefix-between-adjacent-strings-after-removals/)

## 一、题意与约束

给你一个字符串数组 `words`，对于范围 `[0, words.length - 1]` 内的每个下标 `i`，执行以下步骤：

- 从 `words` 数组中移除下标 `i` 处的元素。

- 计算修改后的数组中所有 <strong>相邻对</strong>之间的 <strong>最长公共前缀</strong>的长度。

返回一个数组 `answer`，其中 `answer[i]` 是移除下标 `i` 后，相邻对之间最长公共前缀的长度。如果 <strong>不存在</strong>相邻对，或者 <strong>不存在</strong>公共前缀，则 `answer[i]` 应为 0。

字符串的前缀是从字符串的开头开始延伸到任意位置的子字符串。

<strong>示例 1：</strong>

<strong>输入：</strong> words = ["jump","run","run","jump","run"]

<strong>输出：</strong> [3,0,0,3,3]

<strong>解释：</strong>

- 移除下标 0：

- `words` 变为 `["run", "run", "jump", "run"]`

- 最长的相邻对是 `["run", "run"]`，其公共前缀为 `"run"`（长度为 3）

- 移除下标 1：

- `words` 变为 `["jump", "run", "jump", "run"]`

- 没有相邻对有公共前缀（长度为 0）

- 移除下标 2：

- `words` 变为 `["jump", "run", "jump", "run"]`

- 没有相邻对有公共前缀（长度为 0）

- 移除下标 3：

- `words` 变为 `["jump", "run", "run", "run"]`

- 最长的相邻对是 `["run", "run"]`，其公共前缀为 `"run"`（长度为 3）

- 移除下标 4：

- `words` 变为 `["jump", "run", "run", "jump"]`

- 最长的相邻对是 `["run", "run"]`，其公共前缀为 `"run"`（长度为 3）

<strong>示例 2：</strong>

<strong>输入：</strong> words = ["dog","racer","car"]

<strong>输出：</strong> [0,0,0]

<strong>解释：</strong>

- 移除任意下标都会导致答案为 0。

<strong>提示：</strong>

- `1 <= words.length <= 10⁵`

- `1 <= words[i].length <= 10⁴`

- `words[i]` 仅由小写英文字母组成。

- `words[i]` 的长度总和不超过 `10⁵`。

## 二、思考过程

先抓住题目的对象与目标：**相邻字符串之间的最长公共前缀**。它被标记为「数组、字符串」，难度为「中等」。

第一层思考：字符串问题的核心是“前缀/后缀/模式”的复用。哈希、KMP、字典树或后缀结构都是把重复比较压缩成可复用的信息。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **字符串**。形式化建模如下：

字符串 $s=s_0s_1\cdots s_{n-1}$ 的前缀函数定义为
$$\pi[i]=\max\lbrace k<i: s[0..k-1]=s[i-k+1..i]\rbrace.$$
它刻画“既是前缀又是后缀”的最长长度，使模式匹配在均摊 $O(n)$ 内完成。

![字符串结构示意图](../assets/diagrams/string.svg)

*图：前缀复用：预处理模式，文本指针不回溯。*

## 四、算法设计

1. 确定前缀/模式结构
2. 预处理哈希或前缀函数
3. 线性扫描匹配
4. 汇总匹配位置

## 五、代码实现

```python3
class Solution:
    def longestCommonPrefix(self, words: List[str]) -> List[int]:
        n = len(words)
        def lcp(a, b):
            k = 0
            while k < len(a) and k < len(b) and a[k] == b[k]:
                k += 1
            return k
        arr = [lcp(words[i], words[i + 1]) for i in range(n - 1)]
        m = len(arr)
        pre = [0] * (m + 1)
        for i in range(m):
            pre[i + 1] = max(pre[i], arr[i])
        suf = [0] * (m + 1)
        for i in range(m - 1, -1, -1):
            suf[i] = max(suf[i + 1], arr[i])
        out = []
        for i in range(n):
            best = 0
            # pairs removed: (i-1), (i)
            left = pre[i - 1] if i - 1 >= 0 else 0
            right = suf[i + 1] if i + 1 <= m else 0
            best = max(left, right)
            if 0 < i < n - 1:
                best = max(best, lcp(words[i - 1], words[i + 1]))
            out.append(best)
        return out

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 6 行：`while k < len(a) and k < len(b) and a[k] == b[k]:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 8 行 `return k`；第 27 行 `return out` |

代码的骨架是“维护 字符串 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

前缀函数保持“最长真前缀等于后缀”的定义；失配时沿 border 链回退不会跳过可行长度。

## 八、复杂度分析

- **时间**：O(n)（一次扫描）或 O(n log n)
- **空间**：O(n)（前缀/后缀结构）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空串
- 大小写与字符集
- 前缀函数下标偏移

## 十、算法地图

```mermaid
flowchart LR
    A["读题：相邻字符串之间的最长公共前缀"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

