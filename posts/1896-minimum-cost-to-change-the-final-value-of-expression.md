---
title: "1896. 反转表达式值的最少操作次数"
problem_id: "1896"
slug: "minimum-cost-to-change-the-final-value-of-expression"
difficulty: "困难"
category: "动态规划"
tags: ["栈", "数学", "字符串", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-cost-to-change-the-final-value-of-expression/"
generated: "2026-12-05"
---

# 1896. 反转表达式值的最少操作次数

> **难度**：困难　**主题**：栈 · 数学 · 字符串 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-cost-to-change-the-final-value-of-expression/)

## 一、题意与约束

给你一个 <strong>有效的</strong> 布尔表达式，用字符串 `expression` 表示。这个字符串包含字符 `'1'`，`'0'`，`'&'`（按位 <strong>与</strong> 运算），`'|'`（按位 <strong>或</strong> 运算），`'('` 和 `')'` 。

- 比方说，`"()1|1"` 和 `"(1)&()"` <strong>不是有效</strong> 布尔表达式。而 `"1"`， `"(((1))|(0))"` 和 `"1|(0&(1))"` 是 <strong>有效</strong> 布尔表达式。

你的目标是将布尔表达式的 <strong>值</strong> <strong>反转</strong>（也就是将 `0` 变为 `1` ，或者将 `1` 变为 `0`），请你返回达成目标需要的 <strong>最少操作</strong> 次数。

- 比方说，如果表达式 `expression = "1|1|(0&0)&1"` ，它的 <strong>值</strong> 为 `1|1|(0&0)&1 = 1|1|0&1 = 1|0&1 = 1&1 = 1` 。我们想要执行操作将 <strong>新的</strong> 表达式的值变成 `0` 。

可执行的 <strong>操作</strong> 如下：

- 将一个 `'1'` 变成一个 `'0'` 。

- 将一个 `'0'` 变成一个 `'1'` 。

- 将一个 `'&'` 变成一个 `'|'` 。

- 将一个 `'|'` 变成一个 `'&'` 。

<strong>注意：</strong>`'&'` 的 <strong>运算优先级</strong> 与 `'|'` <strong>相同</strong> 。计算表达式时，括号优先级 <strong>最高</strong> ，然后按照 <strong>从左到右</strong> 的顺序运算。

<strong>示例 1：</strong>

```
输入：expression = "1&(0|1)"
输出：1
解释：我们可以将 "1&(0|1)" 变成 "1&(0&1)" ，执行的操作为将一个 '|' 变成一个 '&' ，执行了 1 次操作。
新表达式的值为 0 。
```

<strong>示例 2：</strong>

```
输入：expression = "(0&0)&(0&0&0)"
输出：3
解释：我们可以将 "(0&0)&(0&0&0)" 变成 "(0|1)|(0&0&0)" ，执行了 3 次操作。
新表达式的值为 1 。
```

<strong>示例 3：</strong>

```
输入：expression = "(0|(1|0&1))"
输出：1
解释：我们可以将 "(0|(1|0&1))" 变成 "(0|(0|0&1))" ，执行了 1 次操作。
新表达式的值为 0 。
```

<strong>提示：</strong>

- `1 <= expression.length <= 10⁵`

- `expression` 只包含 `'1'`，`'0'`，`'&'`，`'|'`，`'('` 和 `')'`

- 所有括号都有与之匹配的对应括号。

- 不会有空的括号（也就是说 `"()"` 不是 `expression` 的子字符串）。

## 二、思考过程

先抓住题目的对象与目标：**反转表达式值的最少操作次数**。它被标记为「栈、数学、字符串、动态规划」，难度为「困难」。

第一层思考：把“求一个最优值/方案数”转成“求一组状态的值”。先确定最后一步从哪里来，再倒推状态转移；用表格保存重叠子问题的答案，避免重复搜索。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **动态规划**。形式化建模如下：

设状态集合为 $S$，$dp[s]$ 表示到达状态 $s$ 的最优值或方案数。转移写作
$$dp[s]=\operatorname*{opt}_{t\in \operatorname{pre}(s)}\lbrace dp[t]\oplus w(t,s)\rbrace,$$
其中 $\operatorname{pre}(s)$ 是前驱集合，$\oplus$ 依题意取加、取最小或计数相加。初始状态满足 $dp[s_0]=base$，最终答案是目标状态的值。

![动态规划结构示意图](../assets/diagrams/dp.svg)

*图：状态依赖图：先算前驱，再算当前状态。*

## 四、算法设计

1. 定义状态与答案的对应关系
2. 写出转移方程和初值
3. 按依赖顺序递推
4. 从目标状态取答案

## 五、代码实现

```python3
class Solution:
    def minOperationsToFlip(self, expression):
        pos=[0]
        def parse():
            a=atom()
            while pos[0]<len(expression) and expression[pos[0]] in '&|':
                op=expression[pos[0]]; pos[0]+=1
                b=atom()
                c0a,c1a,va=a; c0b,c1b,vb=b
                if op=='&':
                    c0=min(c0a,c0b,1+c0a+c0b); c1=min(c1a+c1b,1+min(c1a,c1b)); v=va&vb
                else:
                    c0=min(c0a+c0b,1+min(c0a,c0b)); c1=min(c1a,c1b,1+c1a+c1b); v=va|vb
                a=(c0,c1,v)
            return a
        def atom():
            ch=expression[pos[0]]
            if ch=='(':
                pos[0]+=1; r=parse(); pos[0]+=1; return r
            pos[0]+=1
            return (0,1,0) if ch=='0' else (1,0,1)
        c0,c1,v=parse()
        return c1 if v==0 else c0
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 6 行：`while pos[0]<len(expression) and expression[pos[0]] in '&|':` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 15 行 `return a`；第 19 行 `pos[0]+=1; r=parse(); pos[0]+=1; return r` |

代码的骨架是“维护 动态规划 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

归纳假设：所有前驱状态的最优值已正确。转移枚举了到达当前状态的最后一步，故不漏解；取最优或计数相加保持最优性/计数完备性。

## 八、复杂度分析

- **时间**：O(状态数 × 单状态转移数)，常见为 O(n)、O(n²) 或 O(n·W)
- **空间**：O(状态数)，可用滚动数组压缩

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 初始化是否覆盖空状态/长度为 1 的状态
- 转移顺序是否保证前驱先算
- 答案取最大值还是计数相加

## 十、算法地图

```mermaid
flowchart LR
    A["读题：反转表达式值的最少操作次数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

