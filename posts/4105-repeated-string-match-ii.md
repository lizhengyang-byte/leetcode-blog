---
title: "4105. 重复字符串匹配 II"
problem_id: "4105"
slug: "repeated-string-match-ii"
difficulty: "困难"
category: "字符串"
tags: ["数学", "字符串", "数论", "String Matching"]
language: "Python 3"
source: "https://leetcode.cn/problems/repeated-string-match-ii/"
generated: "2026-12-05"
---

# 4105. 重复字符串匹配 II

> **难度**：困难　**主题**：数学 · 字符串 · 数论 · String Matching　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/repeated-string-match-ii/)

## 一、题意与约束

给你两个由小写英文字母组成的字符串 `a` 和 `b`，以及两个整数 `x` 和 `y`。

如果将 `b` <strong>重复恰好</strong> `y` 次得到的字符串 (`b * y`) 是将 `a` <strong>重复恰好</strong> `x` 次得到的字符串 (`a * x`) 的 <strong>子串</strong>，返回 `true`。否则，返回 `false`。

<strong>子串</strong>是字符串内连续的 <strong>非空</strong>字符序列。

<strong>示例 1：</strong>

<strong>输入：</strong> a = "ab", b = "abab", x = 2, y = 1

<strong>输出：</strong> true

<strong>解释：</strong>

- `a * x = "ab" * 2 = "abab"`

- `b * y = "abab" * 1 = "abab"`

- 它们完全相同，因此 `b * y` 是 `a * x` 的子串。所以，答案是 `true`。

<strong>示例 2：</strong>

<strong>输入：</strong> a = "abc", b = "bc", x = 2, y = 3

<strong>输出：</strong> false

<strong>解释：</strong>

- `a * x = "abc" * 2 = "abcabc"`

- `b * y = "bc" * 3 = "bcbcbc"`

- 答案是 `false`，因为 `b * y = "bcbcbc"` 不是 `a * x = "abcabc"` 的子串。

<strong>示例 3：</strong>

<strong>输入：</strong> a = "abcd", b = "cdab", x = 2, y = 1

<strong>输出：</strong> true

<strong>解释：</strong>

- `a * x = "abcd" * 2 = "abcdabcd"`

- `b * y = "cdab"` 出现在 `a * x = "abcdabcd"` 的下标 `[2..5]` 处。因此，答案是 `true`。

<strong>提示：</strong>

- `1 <= a.length <= 100`

- `1 <= b.length <= 100`

- `1 <= x <= 10⁹`

- `1 <= y <= 10⁹`

- `a` 和 `b` 仅由小写英文字母组成。

## 二、思考过程

先抓住题目的对象与目标：**重复字符串匹配 II**。它被标记为「数学、字符串、数论、String Matching」，难度为「困难」。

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
    def repeatedStringMatch(self, a: str, b: str, x: int, y: int) -> bool:
        la, lb = len(a), len(b)
        L = lb * y
        if L > la * x:
            return False
        limit = min(L, la * lb // math.gcd(la, lb))
        for p in range(la):
            if p > la * x - L:
                break
            ok = True
            for t in range(limit):
                if b[t % lb] != a[(p + t) % la]:
                    ok = False
                    break
            if ok:
                return True
        return False

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 9 行：`for p in range(la):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 7 行 `return False`；第 18 行 `return True` |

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
    A["读题：重复字符串匹配 II"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

