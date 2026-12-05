---
title: "1307. 口算难题"
problem_id: "1307"
slug: "verbal-arithmetic-puzzle"
difficulty: "困难"
category: "字符串"
tags: ["数组", "数学", "字符串", "回溯"]
language: "Python 3"
source: "https://leetcode.cn/problems/verbal-arithmetic-puzzle/"
generated: "2026-12-05"
---

# 1307. 口算难题

> **难度**：困难　**主题**：数组 · 数学 · 字符串 · 回溯　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/verbal-arithmetic-puzzle/)

## 一、题意与约束

给你一个方程，左边用 `words` 表示，右边用 `result` 表示。

你需要根据以下规则检查方程是否可解：

- 每个字符都会被解码成一位数字（0 - 9）。

- 每对不同的字符必须映射到不同的数字。

- 每个 `words[i]` 和 `result` 都会被解码成一个没有前导零的数字。

- 左侧数字之和（`words`）等于右侧数字（`result`）。 

如果方程可解，返回 `True`，否则返回 `False`。

<strong>示例 1：</strong>

```
输入：words = ["SEND","MORE"], result = "MONEY"
输出：true
解释：映射 'S'-> 9, 'E'->5, 'N'->6, 'D'->7, 'M'->1, 'O'->0, 'R'->8, 'Y'->'2'
所以 "SEND" + "MORE" = "MONEY" , 9567 + 1085 = 10652
```

<strong>示例 2：</strong>

```
输入：words = ["SIX","SEVEN","SEVEN"], result = "TWENTY"
输出：true
解释：映射 'S'-> 6, 'I'->5, 'X'->0, 'E'->8, 'V'->7, 'N'->2, 'T'->1, 'W'->'3', 'Y'->4
所以 "SIX" + "SEVEN" + "SEVEN" = "TWENTY" , 650 + 68782 + 68782 = 138214
```

<strong>示例 3：</strong>

```
输入：words = ["LEET","CODE"], result = "POINT"
输出：false
解释：不存在任何可能的映射满足该方程，因此我们返回 false。
请注意，两个不同的字符不能映射到同一个数字。
```

<strong>提示：</strong>

- `2 <= words.length <= 5`

- `1 <= words[i].length, results.length <= 7`

- `words[i], result` 只含有大写英文字母

- 表达式中使用的不同字符数最大为 10

## 二、思考过程

先抓住题目的对象与目标：**口算难题**。它被标记为「数组、数学、字符串、回溯」，难度为「困难」。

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
    def isSolvable(self, words: list[str], result: str) -> bool:
        n = len(result)
        if any(len(w) > n for w in words):
            return False
        letters = set(result)
        for w in words:
            letters |= set(w)
        arr = list(letters)
        idx = {c: i for i, c in enumerate(arr)}
        L = len(arr)
        lead = set()
        for w in words:
            if len(w) > 1:
                lead.add(idx[w[0]])
        if len(result) > 1:
            lead.add(idx[result[0]])
        wr = [[idx[ch] for ch in w] for w in words]
        rr = [idx[c] for c in result]
        assigned = [-1] * L
        used = [False] * 10
        import sys
        sys.setrecursionlimit(10000)
        def dfs(col, wi, carry, acc):
            if col == n:
                return carry == 0 and acc == 0
            if wi == len(words):
                total = acc + carry
                rd = rr[n - 1 - col]
                d = total % 10
                ncar = total // 10
                cur = assigned[rd]
                if cur >= 0:
                    if cur != d:
                        return False
                    if col == n - 1 and cur == 0 and rd in lead:
                        return False
                    return dfs(col + 1, 0, ncar, 0)
                if used[d]:
                    return False
                if d == 0 and rd in lead:
                    return False
                assigned[rd] = d; used[d] = True
                ok = dfs(col + 1, 0, ncar, 0)
                assigned[rd] = -1; used[d] = False
                return ok
            w = words[wi]
            if col >= len(w):
                return dfs(col, wi + 1, carry, acc)
            li = wr[wi][len(w) - 1 - col]
            d = assigned[li]
            if d >= 0:
                if d == 0 and col == len(w) - 1 and li in lead:
                    return False
                return dfs(col, wi + 1, carry, acc + d)
            for cand in range(10):
                if used[cand]:
                    continue
                if cand == 0 and col == len(w) - 1 and li in lead:
                    continue
                assigned[li] = cand; used[cand] = True
                if dfs(col, wi + 1, carry, acc + cand):
                    assigned[li] = -1; used[cand] = False
                    return True
                assigned[li] = -1; used[cand] = False
            return False
        return dfs(0, 0, 0, 0)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 4 行：`if any(len(w) > n for w in words):` |
| 分支 | 16 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；搜索函数展开状态空间 |
| 返回 | 第 5 行 `return False`；第 26 行 `return carry == 0 and acc == 0` |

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
    A["读题：口算难题"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

