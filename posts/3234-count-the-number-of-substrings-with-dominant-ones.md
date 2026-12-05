---
title: "3234. 统计 1 显著的字符串的数量"
problem_id: "3234"
slug: "count-the-number-of-substrings-with-dominant-ones"
difficulty: "中等"
category: "字符串"
tags: ["字符串", "枚举"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-the-number-of-substrings-with-dominant-ones/"
generated: "2026-12-05"
---

# 3234. 统计 1 显著的字符串的数量

> **难度**：中等　**主题**：字符串 · 枚举　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-the-number-of-substrings-with-dominant-ones/)

## 一、题意与约束

给你一个二进制字符串 `s`。

请你统计并返回其中 <strong>1 显著</strong> 的 子字符串 的数量。

如果字符串中 1 的数量 <strong>大于或等于</strong> 0 的数量的 <strong>平方</strong>，则认为该字符串是一个 <strong>1 显著</strong> 的字符串 。

<strong>示例 1：</strong>

<strong>输入：</strong>s = "00011"

<strong>输出：</strong>5

<strong>解释：</strong>

1 显著的子字符串如下表所示。

| i | j | s[i..j] | 0 的数量 | 1 的数量 |
| --- | --- | --- | --- | --- |
| 3 | 3 | 1 | 0 | 1 |
| 4 | 4 | 1 | 0 | 1 |
| 2 | 3 | 01 | 1 | 1 |
| 3 | 4 | 11 | 0 | 2 |
| 2 | 4 | 011 | 1 | 2 |

<strong>示例 2：</strong>

<strong>输入：</strong>s = "101101"

<strong>输出：</strong>16

<strong>解释：</strong>

1 不显著的子字符串如下表所示。

总共有 21 个子字符串，其中 5 个是 1 不显著字符串，因此有 16 个 1 显著子字符串。

| i | j | s[i..j] | 0 的数量 | 1 的数量 |
| --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 0 |
| 4 | 4 | 0 | 1 | 0 |
| 1 | 4 | 0110 | 2 | 2 |
| 0 | 4 | 10110 | 2 | 3 |
| 1 | 5 | 01101 | 2 | 3 |

<strong>提示：</strong>

- `1 <= s.length <= 4 * 10⁴`

- `s` 仅包含字符 `'0'` 和 `'1'`。

## 二、思考过程

先抓住题目的对象与目标：**统计 1 显著的字符串的数量**。它被标记为「字符串、枚举」，难度为「中等」。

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
    def numberOfSubstrings(self, s: str) -> int:
        n = len(s)
        pref = [0] * (n + 1)
        for i, ch in enumerate(s):
            pref[i + 1] = pref[i] + (ch == '1')
        Z = [i for i, ch in enumerate(s) if ch == '0']
        ans = 0
        run = 0
        for ch in s + '0':
            if ch == '1':
                run += 1
            else:
                ans += run * (run + 1) // 2
                run = 0
        z = len(Z)
        pos = 0
        for i in range(n):
            while pos < z and Z[pos] < i:
                pos += 1
            if pos == z:
                continue
            t = pos
            while t < z:
                zc = t - pos + 1
                ones = pref[Z[t] + 1] - pref[i]
                nxt = Z[t + 1] if t + 1 < z else n
                gap = nxt - Z[t] - 1
                need = zc * zc
                deficit = need - ones
                cnt = gap + 1 - (deficit if deficit > 0 else 0)
                if cnt > 0:
                    ans += cnt
                if need > n:
                    break
                t += 1
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 5 行：`for i, ch in enumerate(s):` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 37 行 `return ans` |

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
    A["读题：统计 1 显著的字符串的数量"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

