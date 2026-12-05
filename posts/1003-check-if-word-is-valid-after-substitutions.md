---
title: "1003. 检查替换后的词是否有效"
problem_id: "1003"
slug: "check-if-word-is-valid-after-substitutions"
difficulty: "中等"
category: "字符串"
tags: ["栈", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/check-if-word-is-valid-after-substitutions/"
generated: "2026-12-05"
---

# 1003. 检查替换后的词是否有效

> **难度**：中等　**主题**：栈 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/check-if-word-is-valid-after-substitutions/)

## 一、题意与约束

给你一个字符串 `s` ，请你判断它是否 <strong>有效</strong> 。

字符串 `s` <strong>有效</strong> 需要满足：假设开始有一个空字符串 `t = ""` ，你可以执行 <strong>任意次</strong> 下述操作将<strong></strong>`t`<strong>转换为</strong>`s` ：

- 将字符串 `"abc"` 插入到 `t` 中的任意位置。形式上，`t` 变为 `t<sub>left</sub>+ "abc" + t<sub>right</sub>`，其中 `t == t<sub>left</sub>+ t<sub>right</sub>` 。注意，`t<sub>left</sub>` 和 `t<sub>right</sub>` 可能为 <strong>空</strong> 。

如果字符串 `s` 有效，则返回 `true`；否则，返回 `false`。

<strong>示例 1：</strong>

```
输入：s = "aabcbc"
输出：true
解释：
"" -> "abc" -> "aabcbc"
因此，"aabcbc" 有效。
```

<strong>示例 2：</strong>

```
输入：s = "abcabcababcc"
输出：true
解释：
"" -> "abc" -> "abcabc" -> "abcabcabc" -> "abcabcababcc"
因此，"abcabcababcc" 有效。
```

<strong>示例 3：</strong>

```
输入：s = "abccba"
输出：false
解释：执行操作无法得到 "abccba" 。
```

<strong>提示：</strong>

- `1 <= s.length <= 2 * 10⁴`

- `s` 由字母 `'a'`、`'b'` 和 `'c'` 组成

## 二、思考过程

先抓住题目的对象与目标：**检查替换后的词是否有效**。它被标记为「栈、字符串」，难度为「中等」。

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
    def isValid(self, s):
        st = []
        for ch in s:
            st.append(ch)
            if len(st) >= 3 and st[-3:] == ['a', 'b', 'c']:
                del st[-3:]
        return not st

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 4 行：`for ch in s:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 8 行 `return not st` |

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
    A["读题：检查替换后的词是否有效"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

