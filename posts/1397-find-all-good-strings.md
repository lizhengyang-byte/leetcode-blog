---
title: "1397. 找到所有好字符串"
problem_id: "1397"
slug: "find-all-good-strings"
difficulty: "困难"
category: "动态规划"
tags: ["字符串", "动态规划", "String Matching"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-all-good-strings/"
generated: "2026-12-05"
---

# 1397. 找到所有好字符串

> **难度**：困难　**主题**：字符串 · 动态规划 · String Matching　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-all-good-strings/)

## 一、题意与约束

给你两个长度为 `n` 的字符串 `s1` 和 `s2` ，以及一个字符串 `evil` 。请你返回 <strong>好字符串</strong>的数目。

<strong>好字符串</strong> 的定义为：它的长度为 `n` ，字典序大于等于 `s1` ，字典序小于等于 `s2` ，且不包含 `evil` 为子字符串。

由于答案可能很大，请你返回答案对 `10⁹+ 7` 取余的结果。

<strong>示例 1：</strong>

```
输入：n = 2, s1 = "aa", s2 = "da", evil = "b"
输出：51 
解释：总共有 25 个以 'a' 开头的好字符串："aa"，"ac"，"ad"，...，"az"。还有 25 个以 'c' 开头的好字符串："ca"，"cc"，"cd"，...，"cz"。最后，还有一个以 'd' 开头的好字符串："da"。
```

<strong>示例 2：</strong>

```
输入：n = 8, s1 = "leetcode", s2 = "leetgoes", evil = "leet"
输出：0 
解释：所有字典序大于等于 s1 且小于等于 s2 的字符串都以 evil 字符串 "leet" 开头。所以没有好字符串。
```

<strong>示例 3：</strong>

```
输入：n = 2, s1 = "gx", s2 = "gz", evil = "x"
输出：2
```

<strong>提示：</strong>

- `s1.length == n`

- `s2.length == n`

- `s1 <= s2`

- `1 <= n <= 500`

- `1 <= evil.length <= 50`

- 所有字符串都只包含小写英文字母。

## 二、思考过程

先抓住题目的对象与目标：**找到所有好字符串**。它被标记为「字符串、动态规划、String Matching」，难度为「困难」。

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
    def findGoodStrings(self, n, s1, s2, evil):
        MOD = 10 ** 9 + 7
        m = len(evil)
        fail = [0] * m
        k = 0
        for i in range(1, m):
            while k and evil[i] != evil[k]:
                k = fail[k - 1]
            if evil[i] == evil[k]:
                k += 1
            fail[i] = k
        trans = [[0] * 26 for _ in range(m)]
        for st in range(m):
            for c in range(26):
                ch = chr(97 + c)
                j = st
                while j and evil[j] != ch:
                    j = fail[j - 1]
                if evil[j] == ch:
                    j += 1
                trans[st][c] = j
        def count_le(bound):
            memo = {}
            def dfs(i, st, tight):
                if st == m:
                    return 0
                if i == len(bound):
                    return 1
                key = (i, st, tight)
                if key in memo:
                    return memo[key]
                limit = ord(bound[i]) - 97 if tight else 25
                res = 0
                for c in range(limit + 1):
                    ns = trans[st][c]
                    res += dfs(i + 1, ns, tight and c == limit)
                memo[key] = res % MOD
                return memo[key]
            return dfs(0, 0, True)
        total = (count_le(s2) - count_le(s1)) % MOD
        ok = True
        st = 0
        for ch in s1:
            st = trans[st][ord(ch) - 97]
            if st == m:
                ok = False
                break
        if ok:
            total = (total + 1) % MOD
        return total % MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 7 行：`for i in range(1, m):` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引；搜索函数展开状态空间 |
| 返回 | 第 27 行 `return 0`；第 29 行 `return 1` |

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
    A["读题：找到所有好字符串"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

