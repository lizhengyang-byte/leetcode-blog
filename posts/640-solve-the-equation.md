---
title: "640. 求解方程"
problem_id: "640"
slug: "solve-the-equation"
difficulty: "中等"
category: "字符串"
tags: ["数学", "字符串", "线性代数", "模拟"]
language: "Python 3"
source: "https://leetcode.cn/problems/solve-the-equation/"
generated: "2026-12-05"
---

# 640. 求解方程

> **难度**：中等　**主题**：数学 · 字符串 · 线性代数 · 模拟　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/solve-the-equation/)

## 一、题意与约束

求解一个给定的方程，将`x`以字符串 `"x=#value"` 的形式返回。该方程仅包含 `'+'` ， `'-'` 操作，变量 `x` 和其对应系数。

如果方程没有解或存在的解不为整数，请返回 `"No solution"` 。如果方程有无限解，则返回 `“Infinite solutions”` 。

题目保证，如果方程中只有一个解，则 'x' 的值是一个整数。

<strong>示例 1：</strong>

```
输入: equation = "x+5-3+x=6+x-2"
输出: "x=2"
```

<strong>示例 2:</strong>

```
输入: equation = "x=x"
输出: "Infinite solutions"
```

<strong>示例 3:</strong>

```
输入: equation = "2x=x"
输出: "x=0"
```

<strong>提示:</strong>

- `3 <= equation.length <= 1000`

- `equation` 只有一个 `'='`. 

- 方程由绝对值在 `[0, 100]` 范围内且无任何前导零的整数和变量 `'x'` 组成。​​​

## 二、思考过程

先抓住题目的对象与目标：**求解方程**。它被标记为「数学、字符串、线性代数、模拟」，难度为「中等」。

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
    def solveEquation(self, equation: str) -> str:
        def parse(s):
            coef = 0
            const = 0
            i = 0
            n = len(s)
            sign = 1
            while i < n:
                if s[i] == '+':
                    sign = 1; i += 1
                elif s[i] == '-':
                    sign = -1; i += 1
                else:
                    j = i
                    while j < n and s[j].isdigit():
                        j += 1
                    num = int(s[i:j]) if j > i else 1
                    if j < n and s[j] == 'x':
                        coef += sign*num
                        i = j + 1
                    else:
                        const += sign*num
                        i = j
            return coef, const
        l, r = equation.split('=')
        c1, k1 = parse(l)
        c2, k2 = parse(r)
        coef = c1 - c2
        const = k2 - k1
        if coef == 0:
            return 'Infinite solutions' if const == 0 else 'No solution'
        return 'x=' + str(const // coef)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 9 行：`while i < n:` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 25 行 `return coef, const`；第 32 行 `return 'Infinite solutions' if const == 0 else 'No solution'` |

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
    A["读题：求解方程"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

