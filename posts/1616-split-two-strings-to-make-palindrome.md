---
title: "1616. 分割两个字符串得到回文串"
problem_id: "1616"
slug: "split-two-strings-to-make-palindrome"
difficulty: "中等"
category: "字符串"
tags: ["双指针", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/split-two-strings-to-make-palindrome/"
generated: "2026-12-05"
---

# 1616. 分割两个字符串得到回文串

> **难度**：中等　**主题**：双指针 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/split-two-strings-to-make-palindrome/)

## 一、题意与约束

给你两个字符串 `a` 和 `b` ，它们长度相同。请你选择一个下标，将两个字符串都在 <strong>相同的下标</strong>分割开。由 `a` 可以得到两个字符串： `a<sub>prefix</sub>` 和 `a<sub>suffix</sub>` ，满足 `a = a<sub>prefix</sub>+ a<sub>suffix</sub>`<sub></sub>，同理，由 `b` 可以得到两个字符串 `b<sub>prefix</sub>` 和 `b<sub>suffix</sub>` ，满足 `b = b<sub>prefix</sub>+ b<sub>suffix</sub>` 。请你判断 `a<sub>prefix</sub>+ b<sub>suffix</sub>` 或者 `b<sub>prefix</sub>+ a<sub>suffix</sub>` 能否构成回文串。

当你将一个字符串 `s` 分割成 `s<sub>prefix</sub>` 和 `s<sub>suffix</sub>` 时， `s<sub>suffix</sub>` 或者 `s<sub>prefix</sub>` 可以为空。比方说， `s = "abc"` 那么 `"" + "abc"` ， `"a" + "bc"`， `"ab" + "c"` 和 `"abc" + ""` 都是合法分割。

如果 <strong>能构成回文字符串</strong> ，那么请返回 `true`，否则返回<em></em>`false` 。

<strong>注意</strong>， `x + y` 表示连接字符串 `x` 和 `y` 。

<strong>示例 1：</strong>

```
输入：a = "x", b = "y"
输出：true
解释：如果 a 或者 b 是回文串，那么答案一定为 true ，因为你可以如下分割：
aprefix = "", asuffix = "x"
bprefix = "", bsuffix = "y"
那么 aprefix + bsuffix = "" + "y" = "y" 是回文串。
```

<strong>示例 2：</strong>

```
输入：a = "xbdef", b = "xecab"
输出：false
```

<strong>示例 3：</strong>

```
输入：a = "ulacfd", b = "jizalu"
输出：true
解释：在下标为 3 处分割：
aprefix = "ula", asuffix = "cfd"
bprefix = "jiz", bsuffix = "alu"
那么 aprefix + bsuffix = "ula" + "alu" = "ulaalu" 是回文串。
```

<strong>提示：</strong>

- `1 <= a.length, b.length <= 10⁵`

- `a.length == b.length`

- `a` 和 `b` 都只包含小写英文字母

## 二、思考过程

先抓住题目的对象与目标：**分割两个字符串得到回文串**。它被标记为「双指针、字符串」，难度为「中等」。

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
    def checkPalindromeFormation(self, a, b):
        def ok(x, y):
            i, j = 0, len(x) - 1
            while i < j and x[i] == y[j]:
                i += 1
                j -= 1
            if i >= j:
                return True
            s1 = x[i:j + 1]
            s2 = y[i:j + 1]
            return s1 == s1[::-1] or s2 == s2[::-1]
        return ok(a, b) or ok(b, a)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 5 行：`while i < j and x[i] == y[j]:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 9 行 `return True`；第 12 行 `return s1 == s1[::-1] or s2 == s2[::-1]` |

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
    A["读题：分割两个字符串得到回文串"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

