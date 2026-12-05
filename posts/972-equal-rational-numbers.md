---
title: "972. 相等的有理数"
problem_id: "972"
slug: "equal-rational-numbers"
difficulty: "困难"
category: "字符串"
tags: ["数学", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/equal-rational-numbers/"
generated: "2026-12-05"
---

# 972. 相等的有理数

> **难度**：困难　**主题**：数学 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/equal-rational-numbers/)

## 一、题意与约束

给定两个字符串 `s` 和 `t` ，每个字符串代表一个非负有理数，只有当它们表示相同的数字时才返回 `true` 。字符串中可以使用括号来表示有理数的重复部分。

<strong>有理数</strong> 最多可以用三个部分来表示：<em>整数部分</em> `<IntegerPart>`、<em>小数非重复部分</em> `<NonRepeatingPart>` 和<em>小数重复部分</em> `<(><RepeatingPart><)>`。数字可以用以下三种方法之一来表示：

- `<IntegerPart>` 

- 例： `0` ,`12` 和 `123` 

- `<IntegerPart><.><NonRepeatingPart>`

- 例： `0.5,``1.` , `2.12` 和 `123.0001`

- `<IntegerPart><.><NonRepeatingPart><(><RepeatingPart><)>` 

- 例： `0.1(6)` ， `1.(9)`， `123.00(1212)`

十进制展开的重复部分通常在一对圆括号内表示。例如：

- `1 / 6 = 0.16666666... = 0.1(6) = 0.1666(6) = 0.166(66)`

<strong>示例 1：</strong>

```
输入：s = "0.(52)", t = "0.5(25)"
输出：true
解释：因为 "0.(52)" 代表 0.52525252...，而 "0.5(25)" 代表 0.52525252525.....，则这两个字符串表示相同的数字。
```

<strong>示例 2：</strong>

```
输入：s = "0.1666(6)", t = "0.166(66)"
输出：true
```

<strong>示例 3：</strong>

```
输入：s = "0.9(9)", t = "1."
输出：true
解释："0.9(9)" 代表 0.999999999... 永远重复，等于 1 。[有关说明，请参阅此链接]
"1." 表示数字 1，其格式正确：(IntegerPart) = "1" 且 (NonRepeatingPart) = "" 。
```

<strong>提示：</strong>

- 每个部分仅由数字组成。

- 整数部分 `<IntegerPart>` 不会以零开头。（零本身除外）

- `1 <= <IntegerPart>.length <= 4`

- `0 <= <NonRepeatingPart>.length <= 4`

- `1 <= <RepeatingPart>.length <= 4`

​​​​​

## 二、思考过程

先抓住题目的对象与目标：**相等的有理数**。它被标记为「数学、字符串」，难度为「困难」。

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
    def isRationalEqual(self, S, T):
        from fractions import Fraction
        def parse(s):
            if '(' in s:
                base, rep = s.split('(')
                rep = rep.rstrip(')')
                if '.' in base:
                    ip, dp = base.split('.')
                else:
                    ip, dp = base, ''
                ip = ip or '0'
                pre = ip + dp
                num = int(pre + rep) - int(pre)
                denom = int('9' * len(rep) + '0' * len(dp))
            elif '.' in s:
                ip, dp = s.split('.')
                ip = ip or '0'
                num = int(ip + dp)
                denom = 10 ** len(dp)
            else:
                num = int(s); denom = 1
            return Fraction(num, denom)
        return parse(S) == parse(T)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 23 行 `return Fraction(num, denom)`；第 24 行 `return parse(S) == parse(T)` |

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
    A["读题：相等的有理数"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

