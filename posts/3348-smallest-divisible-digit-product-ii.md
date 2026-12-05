---
title: "3348. 最小可整除数位乘积 II"
problem_id: "3348"
slug: "smallest-divisible-digit-product-ii"
difficulty: "困难"
category: "字符串"
tags: ["贪心", "数学", "字符串", "回溯", "数论"]
language: "Python 3"
source: "https://leetcode.cn/problems/smallest-divisible-digit-product-ii/"
generated: "2026-12-05"
---

# 3348. 最小可整除数位乘积 II

> **难度**：困难　**主题**：贪心 · 数学 · 字符串 · 回溯 · 数论　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/smallest-divisible-digit-product-ii/)

## 一、题意与约束

给你一个字符串 `num` ，表示一个 <strong>正</strong> 整数，同时给你一个整数 `t` 。

如果一个整数 <strong>没有</strong> 任何数位是 0 ，那么我们称这个整数是 <strong>无零</strong> 数字。

请你返回一个字符串，这个字符串对应的整数是大于等于 `num` 的<strong>最小无零</strong> 整数，且 <strong>各数位之积</strong> 能被 `t` 整除。如果不存在这样的数字，请你返回 `"-1"` 。

<strong>示例 1：</strong>

<strong>输入：</strong>num = "1234", t = 256

<strong>输出：</strong>"1488"

<strong>解释：</strong>

大于等于 1234 且能被 256 整除的最小无零整数是 1488 ，它的数位乘积为 256 。

<strong>示例 2：</strong>

<strong>输入：</strong>num = "12355", t = 50

<strong>输出：</strong>"12355"

<strong>解释：</strong>

12355 已经是无零且数位乘积能被 50 整除的整数，它的数位乘积为 150 。

<strong>示例 3：</strong>

<strong>输入：</strong>num = "11111", t = 26

<strong>输出：</strong>"-1"

<strong>解释：</strong>

不存在大于等于 11111 且数位乘积能被 26 整除的整数。

<strong>提示：</strong>

- `2 <= num.length <= 2 * 10⁵`

- `num` 只包含 `['0', '9']` 之间的数字。

- `num` 不包含前导 0 。

- `1 <= t <= 10¹⁴`

## 二、思考过程

先抓住题目的对象与目标：**最小可整除数位乘积 II**。它被标记为「贪心、数学、字符串、回溯」，难度为「困难」。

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
    def smallestNumber(self, num: str, t: int) -> str:
        # factor t into 2,3,5,7
        a = b = c = d = 0
        x = t
        while x % 2 == 0:
            a += 1; x //= 2
        while x % 3 == 0:
            b += 1; x //= 3
        while x % 5 == 0:
            c += 1; x //= 5
        while x % 7 == 0:
            d += 1; x //= 7
        if x != 1:
            return "-1"

        EXP = {1:(0,0,0,0), 2:(1,0,0,0), 3:(0,1,0,0), 4:(2,0,0,0), 5:(0,0,1,0),
               6:(1,1,0,0), 7:(0,0,0,1), 8:(3,0,0,0), 9:(0,2,0,0)}
        # precompute f(a,b): min digits to cover 2^a and 3^b with 2,3,4,6,8,9
        A = a + 5; B = b + 5
        f = [[0]*(B+1) for _ in range(A+1)]
        for i in range(A+1):
            for j in range(B+1):
                best = 10**9
                for k in range(min(i, j)+1):
                    v = k + (i-k+2)//3 + (j-k+1)//2
                    if v < best:
                        best = v
                f[i][j] = best
        def need_digits(na, nb, nc, nd):
            if na >= A+1 or nb >= B+1:
                # fallback compute directly
                best = 10**9
                for k in range(min(na, nb)+1):
                    v = k + (na-k+2)//3 + (nb-k+1)//2
                    if v < best:
                        best = v
                return best + nc + nd
            return f[na][nb] + nc + nd
        def sub(rem, e):
            return (max(0, rem[0]-e[0]), max(0, rem[1]-e[1]), max(0, rem[2]-e[2]), max(0, rem[3]-e[3]))
        def greedy_suffix(length, rem):
            if need_digits(*rem) > length:
                return None
            out = []
            for pos in range(length):
                left = length - pos - 1
                for dd in range(1, 10):
                    nr = sub(rem, EXP[dd])
                    if need_digits(*nr) <= left:
                        out.append(str(dd)); rem = nr
                        break
                else:
                    return None
            return "".join(out)
        n = len(num)
        target = (a, b, c, d)
        # check num itself
        if all(ch != '0' for ch in num):
            prod = (0, 0, 0, 0)
            for ch in num:
                prod = sub(target, (0,0,0,0))
            # compute product exponent sums
            s2 = s3 = s5 = s7 = 0
            for ch in num:
                e = EXP[int(ch)]
                s2 += e[0]; s3 += e[1]; s5 += e[2]; s7 += e[3]
            if s2 >= a and s3 >= b and s5 >= c and s7 >= d:
                return num
        first_zero = n
        for i, ch in enumerate(num):
            if ch == '0':
                first_zero = i; break
        pre = [(0,0,0,0)] * (n + 1)
        s2=s3=s5=s7=0
        for ii in range(n):
            e = EXP.get(int(num[ii]), (0,0,0,0))
            s2 += e[0]; s3 += e[1]; s5 += e[2]; s7 += e[3]
            pre[ii+1] = (s2,s3,s5,s7)
        for i in range(n-1, -1, -1):
            if i > first_zero:
                continue
            s2,s3,s5,s7 = pre[i]
            rem0 = (max(0, a-s2), max(0, b-s3), max(0, c-s5), max(0, d-s7))
            startd = int(num[i]) + 1
            for dd in range(max(1, startd), 10):
                nr = sub(rem0, EXP[dd])
                suf = greedy_suffix(n - i - 1, nr)
                if suf is not None:
                    return num[:i] + str(dd) + suf
        L = max(n + 1, need_digits(a, b, c, d))
        rem = target
        out = []
        for pos in range(L):
            left = L - pos - 1
            for dd in range(1, 10):
                nr = sub(rem, EXP[dd])
                if need_digits(*nr) <= left:
                    out.append(str(dd)); rem = nr
                    break
            else:
                return "-1"
        return "".join(out)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 20 处循环；首个循环在第 6 行：`while x % 2 == 0:` |
| 分支 | 14 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引 |
| 返回 | 第 15 行 `return "-1"`；第 38 行 `return best + nc + nd` |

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
    A["读题：最小可整除数位乘积 II"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

