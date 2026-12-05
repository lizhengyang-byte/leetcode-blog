---
title: "3292. 形成目标字符串需要的最少字符串数 II"
problem_id: "3292"
slug: "minimum-number-of-valid-strings-to-form-target-ii"
difficulty: "困难"
category: "动态规划"
tags: ["贪心", "线段树", "数组", "字符串", "二分查找", "动态规划", "String Matching", "哈希函数", "滚动哈希"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-number-of-valid-strings-to-form-target-ii/"
generated: "2026-12-05"
---

# 3292. 形成目标字符串需要的最少字符串数 II

> **难度**：困难　**主题**：贪心 · 线段树 · 数组 · 字符串 · 二分查找 · 动态规划 · String Matching · 哈希函数　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-number-of-valid-strings-to-form-target-ii/)

## 一、题意与约束

给你一个字符串数组 `words` 和一个字符串 `target`。

如果字符串 `x` 是 `words` 中<strong>任意</strong>字符串的 前缀，则认为 `x` 是一个 <strong>有效</strong> 字符串。

现计划通过 <strong>连接</strong>有效字符串形成 `target` ，请你计算并返回需要连接的 <strong>最少</strong>字符串数量。如果无法通过这种方式形成 `target`，则返回 `-1`。

<strong>示例 1：</strong>

<strong>输入：</strong> words = ["abc","aaaaa","bcdef"], target = "aabcdabc"

<strong>输出：</strong> 3

<strong>解释：</strong>

target 字符串可以通过连接以下有效字符串形成：

- `words[1]` 的长度为 2 的前缀，即 `"aa"`。

- `words[2]` 的长度为 3 的前缀，即 `"bcd"`。

- `words[0]` 的长度为 3 的前缀，即 `"abc"`。

<strong>示例 2：</strong>

<strong>输入：</strong> words = ["abababab","ab"], target = "ababaababa"

<strong>输出：</strong> 2

<strong>解释：</strong>

target 字符串可以通过连接以下有效字符串形成：

- `words[0]` 的长度为 5 的前缀，即 `"ababa"`。

- `words[0]` 的长度为 5 的前缀，即 `"ababa"`。

<strong>示例 3：</strong>

<strong>输入：</strong> words = ["abcdef"], target = "xyz"

<strong>输出：</strong> -1

<strong>提示：</strong>

- `1 <= words.length <= 100`

- `1 <= words[i].length <= 5 * 10⁴`

- 输入确保 `sum(words[i].length) <= 10⁵`.

- `words[i]` 只包含小写英文字母。

- `1 <= target.length <= 5 * 10⁴`

- `target` 只包含小写英文字母。

## 二、思考过程

先抓住题目的对象与目标：**形成目标字符串需要的最少字符串数 II**。它被标记为「贪心、线段树、数组、字符串」，难度为「困难」。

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
from typing import List

class Solution:
    def minValidStrings(self, words: List[str], target: str) -> int:
        M1 = 10**9 + 7
        M2 = 10**9 + 9
        B = 911382323
        hashes = set()
        for w in words:
            h1 = h2 = 0
            for ch in w:
                v = ord(ch) - 96
                h1 = (h1 * B + v) % M1
                h2 = (h2 * B + v) % M2
                hashes.add((h1, h2))

        n = len(target)
        p1 = [0] * (n + 1)
        p2 = [0] * (n + 1)
        pw1 = [1] * (n + 1)
        pw2 = [1] * (n + 1)
        for i, ch in enumerate(target):
            v = ord(ch) - 96
            p1[i + 1] = (p1[i] * B + v) % M1
            p2[i + 1] = (p2[i] * B + v) % M2
            pw1[i + 1] = pw1[i] * B % M1
            pw2[i + 1] = pw2[i] * B % M2

        def hsh(l, L):
            r = l + L
            a = (p1[r] - p1[l] * pw1[L]) % M1
            b = (p2[r] - p2[l] * pw2[L]) % M2
            return a, b

        reach = [0] * n
        for i in range(n):
            lo, hi = 0, n - i
            while lo < hi:
                mid = (lo + hi + 1) >> 1
                if hsh(i, mid) in hashes:
                    lo = mid
                else:
                    hi = mid - 1
            reach[i] = lo

        INF = 10**9
        size = 1
        while size < n + 2:
            size <<= 1
        tree = [INF] * (2 * size)
        tree[size + n] = 0
        for i in range(size - 1, 0, -1):
            tree[i] = min(tree[i << 1], tree[i << 1 | 1])

        def query(l, r):
            l += size
            r += size
            res = INF
            while l <= r:
                if l & 1:
                    if tree[l] < res:
                        res = tree[l]
                    l += 1
                if not (r & 1):
                    if tree[r] < res:
                        res = tree[r]
                    r -= 1
                l >>= 1
                r >>= 1
            return res

        dp = [INF] * (n + 1)
        dp[n] = 0
        for i in range(n - 1, -1, -1):
            if reach[i] == 0:
                continue
            best = query(i + 1, min(n, i + reach[i]))
            if best < INF:
                dp[i] = best + 1
                p = size + i
                tree[p] = dp[i]
                p >>= 1
                while p:
                    tree[p] = min(tree[p << 1], tree[p << 1 | 1])
                    p >>= 1
        return dp[0] if dp[0] < INF else -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 10 处循环；首个循环在第 9 行：`for w in words:` |
| 分支 | 9 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引 |
| 返回 | 第 33 行 `return a, b`；第 70 行 `return res` |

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
    A["读题：形成目标字符串需要的最少字符串数 II"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

