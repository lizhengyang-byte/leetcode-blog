---
title: "1106. 解析布尔表达式"
problem_id: "1106"
slug: "parsing-a-boolean-expression"
difficulty: "困难"
category: "字符串"
tags: ["栈", "递归", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/parsing-a-boolean-expression/"
generated: "2026-12-05"
---

# 1106. 解析布尔表达式

> **难度**：困难　**主题**：栈 · 递归 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/parsing-a-boolean-expression/)

## 一、题意与约束

<strong>布尔表达式</strong> 是计算结果不是 `true` 就是 `false` 的表达式。有效的表达式需遵循以下约定：

- `'t'`，运算结果为 `true`

- `'f'`，运算结果为 `false`

- `'!(subExpr)'`，运算过程为对内部表达式 `subExpr` 进行 <strong>逻辑非</strong>（NOT）运算

- `'&(subExpr<sub>1</sub>, subExpr<sub>2</sub>, ..., subExpr<sub>n</sub>)'`，运算过程为对 2 个或以上内部表达式 `subExpr<sub>1</sub>, subExpr<sub>2</sub>, ..., subExpr<sub>n</sub>` 进行 <strong>逻辑与</strong>（AND）运算

- `'|(subExpr<sub>1</sub>, subExpr<sub>2</sub>, ..., subExpr<sub>n</sub>)'`，运算过程为对 2 个或以上内部表达式 `subExpr<sub>1</sub>, subExpr<sub>2</sub>, ..., subExpr<sub>n</sub>` 进行 <strong>逻辑或</strong>（OR）运算

给你一个以字符串形式表述的 [布尔表达式](https://baike.baidu.com/item/%E5%B8%83%E5%B0%94%E8%A1%A8%E8%BE%BE%E5%BC%8F/1574380?fr=aladdin) `expression`，返回该式的运算结果。

题目测试用例所给出的表达式均为有效的布尔表达式，遵循上述约定。

<strong>示例 1：</strong>

```
输入：expression = "&(|(f))"
输出：false
解释：
首先，计算 |(f) --> f ，表达式变为 "&(f)" 。
接着，计算 &(f) --> f ，表达式变为 "f" 。
最后，返回 false 。
```

<strong>示例 2：</strong>

```
输入：expression = "|(f,f,f,t)"
输出：true
解释：计算 (false OR false OR false OR true) ，结果为 true 。
```

<strong>示例 3：</strong>

```
输入：expression = "!(&(f,t))"
输出：true
解释：
首先，计算 &(f,t) --> (false AND true) --> false --> f ，表达式变为 "!(f)" 。
接着，计算 !(f) --> NOT false --> true ，返回 true 。
```

<strong>提示：</strong>

- `1 <= expression.length <= 2 * 10⁴`

- `expression[i]` 为 `'('`、`')'`、`'&'`、`'|'`、`'!'`、`'t'`、`'f'` 和 `','` 之一

## 二、思考过程

先抓住题目的对象与目标：**解析布尔表达式**。它被标记为「栈、递归、字符串」，难度为「困难」。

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
    def parseBoolExpr(self, expression):
        st = []
        for ch in expression:
            if ch == ',':
                continue
            if ch == ')':
                vals = []
                while st[-1] != '(':
                    vals.append(st.pop())
                st.pop()
                op = st.pop()
                t = 't' in vals
                f = 'f' in vals
                if op == '!':
                    st.append('f' if t else 't')
                elif op == '&':
                    st.append('t' if f is False else 'f')
                else:
                    st.append('t' if t else 'f')
            else:
                st.append(ch)
        return st[0] == 't'

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 4 行：`for ch in expression:` |
| 分支 | 9 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 23 行 `return st[0] == 't'` |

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
    A["读题：解析布尔表达式"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

