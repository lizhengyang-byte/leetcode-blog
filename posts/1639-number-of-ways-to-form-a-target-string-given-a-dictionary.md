---
title: "1639. 通过给定词典构造目标字符串的方案数"
problem_id: "1639"
slug: "number-of-ways-to-form-a-target-string-given-a-dictionary"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "字符串", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/number-of-ways-to-form-a-target-string-given-a-dictionary/"
generated: "2026-12-05"
---

# 1639. 通过给定词典构造目标字符串的方案数

> **难度**：困难　**主题**：数组 · 字符串 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/number-of-ways-to-form-a-target-string-given-a-dictionary/)

## 一、题意与约束

给你一个字符串列表 `words` 和一个目标字符串 `target` 。`words` 中所有字符串都 <strong>长度相同</strong> 。

你的目标是使用给定的 `words` 字符串列表按照下述规则构造 `target` ：

- 从左到右依次构造 `target` 的每一个字符。

- 为了得到 `target` 第 `i` 个字符（下标从 <strong>0</strong> 开始），当 `target[i] = words[j][k]` 时，你可以使用 `words` 列表中第 `j` 个字符串的第 `k` 个字符。

- 一旦你使用了 `words` 中第 `j` 个字符串的第 `k` 个字符，你不能再使用 `words` 字符串列表中任意单词的第 `x` 个字符（`x <= k`）。也就是说，所有单词下标小于等于 `k` 的字符都不能再被使用。

- 请你重复此过程直到得到目标字符串 `target` 。

<strong>请注意</strong>， 在构造目标字符串的过程中，你可以按照上述规定使用 `words` 列表中 <strong>同一个字符串</strong> 的 <strong>多个字符</strong> 。

请你返回使用 `words` 构造 `target` 的方案数。由于答案可能会很大，请对 `10⁹+ 7` <strong>取余</strong> 后返回。

（译者注：此题目求的是有多少个不同的 `k` 序列，详情请见示例。）

<strong>示例 1：</strong>

```
输入：words = ["acca","bbbb","caca"], target = "aba"
输出：6
解释：总共有 6 种方法构造目标串。
"aba" -> 下标为 0 ("acca")，下标为 1 ("bbbb")，下标为 3 ("caca")
"aba" -> 下标为 0 ("acca")，下标为 2 ("bbbb")，下标为 3 ("caca")
"aba" -> 下标为 0 ("acca")，下标为 1 ("bbbb")，下标为 3 ("acca")
"aba" -> 下标为 0 ("acca")，下标为 2 ("bbbb")，下标为 3 ("acca")
"aba" -> 下标为 1 ("caca")，下标为 2 ("bbbb")，下标为 3 ("acca")
"aba" -> 下标为 1 ("caca")，下标为 2 ("bbbb")，下标为 3 ("caca")
```

<strong>示例 2：</strong>

```
输入：words = ["abba","baab"], target = "bab"
输出：4
解释：总共有 4 种不同形成 target 的方法。
"bab" -> 下标为 0 ("baab")，下标为 1 ("baab")，下标为 2 ("abba")
"bab" -> 下标为 0 ("baab")，下标为 1 ("baab")，下标为 3 ("baab")
"bab" -> 下标为 0 ("baab")，下标为 2 ("baab")，下标为 3 ("baab")
"bab" -> 下标为 1 ("abba")，下标为 2 ("baab")，下标为 3 ("baab")
```

<strong>示例 3：</strong>

```
输入：words = ["abcd"], target = "abcd"
输出：1
```

<strong>示例 4：</strong>

```
输入：words = ["abab","baba","abba","baab"], target = "abba"
输出：16
```

<strong>提示：</strong>

- `1 <= words.length <= 1000`

- `1 <= words[i].length <= 1000`

- `words` 中所有单词长度相同。

- `1 <= target.length <= 1000`

- `words[i]` 和 `target` 都仅包含小写英文字母。

## 二、思考过程

先抓住题目的对象与目标：**通过给定词典构造目标字符串的方案数**。它被标记为「数组、字符串、动态规划」，难度为「困难」。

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
    def numWays(self, words, target):
        MOD = 10**9 + 7
        L = len(words[0])
        T = len(target)
        cnt = [[0] * 26 for _ in range(L)]
        for w in words:
            for i, ch in enumerate(w):
                cnt[i][ord(ch) - 97] += 1
        dp = [0] * (T + 1)
        dp[0] = 1
        for c in range(L):
            ch = ord(target[0]) - 97 if T else 0
            for j in range(T, 0, -1):
                k = cnt[c][ord(target[j - 1]) - 97]
                if k:
                    dp[j] = (dp[j] + dp[j - 1] * k) % MOD
        return dp[T]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 6 行：`cnt = [[0] * 26 for _ in range(L)]` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 18 行 `return dp[T]` |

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
    A["读题：通过给定词典构造目标字符串的方案数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

