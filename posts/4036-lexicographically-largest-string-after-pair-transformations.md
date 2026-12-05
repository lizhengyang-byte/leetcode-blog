---
title: "4036. 字符对转换后字典序最大的字符串"
problem_id: "4036"
slug: "lexicographically-largest-string-after-pair-transformations"
difficulty: "中等"
category: "字符串"
tags: ["贪心", "位运算", "数组", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/lexicographically-largest-string-after-pair-transformations/"
generated: "2026-12-05"
---

# 4036. 字符对转换后字典序最大的字符串

> **难度**：中等　**主题**：贪心 · 位运算 · 数组 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/lexicographically-largest-string-after-pair-transformations/)

## 一、题意与约束

给你一个整数数组 `nums`。

对于 `nums` 中的每个整数 `x`，首先生成一个由 `x` 个小写字母 `'a'` 组成的字符串。

你可以执行以下操作任意次（包括零次）：

- 选择两个 <strong>相邻且相同</strong>的字母，并将它们替换为字母表中的下一个字母。

例如，`"aa"` 可以替换为 `"b"`，`"bb"` 可以替换为 `"c"`。对 `"zz"` 则无法进行替换。

对于每个 `x`，请你确定可以获得的 <strong>字典序最大</strong>的字符串。

返回一个字符串数组，其中第 `i` 个字符串是 `nums[i]` 的答案。

在两个字符串不同处的第一个位置，如果字符串 `a` 包含的字母在字母表中的顺序晚于 `b` 中的相应字母，则字符串 `a` <strong>字典序大于</strong>字符串 `b`。如果前 `min(a.length, b.length)` 个字符相同，则较长的字符串字典序更大。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [2,5,7]

<strong>输出：</strong> ["b","ca","cba"]

<strong>解释：</strong>

- `nums[0] = 2`：`"aa"` → `"b"`。

- `nums[1] = 5`：`"aaaaa"` → `"baaa"` → `"bba"` → `"ca"`。

- `nums[2] = 7`：`"aaaaaaa"` → `"baaaaa"` → `"bbaaa"` → `"bbba"` → `"cba"`。

- 因此，`ans = ["b", "ca", "cba"]`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [3,9,1]

<strong>输出：</strong> ["ba","da","a"]

<strong>解释：</strong>

- `nums[0] = 3`：`"aaa"` → `"ba"`。

- `nums[1] = 9`：`"aaaaaaaaa"` → `"baaaaaaa"` → `"bbaaaaa"` → `"bbbaaa"` → `"bbbba"` → `"cbba"` → `"cca"` → `"da"`。

- `nums[2] = 1`：无法进行任何转换，因此结果为 `"a"`。

- 因此，`ans = ["ba", "da", "a"]`。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁸`

## 二、思考过程

先抓住题目的对象与目标：**字符对转换后字典序最大的字符串**。它被标记为「贪心、位运算、数组、字符串」，难度为「中等」。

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
    def largestString(self, nums: list[int]) -> list[str]:
        out = []
        for x in nums:
            parts = []
            rem = x
            while rem > 0:
                p = 1
                # 取不超过 rem 且不超过 2^25 的最大 2 的幂
                while p * 2 <= rem and p * 2 <= (1 << 25):
                    p *= 2
                parts.append(chr(ord('a') + p.bit_length() - 1))
                rem -= p
            out.append(''.join(parts))
        return out

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 5 行：`for x in nums:` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 16 行 `return out` |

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
    A["读题：字符对转换后字典序最大的字符串"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

