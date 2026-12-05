---
title: "3302. 字典序最小的合法序列"
problem_id: "3302"
slug: "find-the-lexicographically-smallest-valid-sequence"
difficulty: "中等"
category: "动态规划"
tags: ["贪心", "双指针", "字符串", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-the-lexicographically-smallest-valid-sequence/"
generated: "2026-12-05"
---

# 3302. 字典序最小的合法序列

> **难度**：中等　**主题**：贪心 · 双指针 · 字符串 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-the-lexicographically-smallest-valid-sequence/)

## 一、题意与约束

给你两个字符串 `word1` 和 `word2` 。

如果一个字符串 `x` 修改 <strong>至多</strong> 一个字符会变成 `y` ，那么我们称它与 `y` <strong>几乎相等</strong> 。

如果一个下标序列 `seq` 满足以下条件，我们称它是 <strong>合法的</strong> ：

- 下标序列是 <strong>升序</strong>的<strong>。</strong>

- 将 `word1` 中这些下标对应的字符 <strong>按顺序</strong> 连接，得到一个与 `word2` <strong>几乎相等</strong> 的字符串。

请你返回一个长度为 `word2.length` 的数组，表示一个 字典序最小 的 <strong>合法</strong> 下标序列。如果不存在这样的序列，请你返回一个 <strong>空</strong> 数组。

<strong>注意</strong> ，答案数组必须是字典序最小的下标数组，而 <strong>不是</strong> 由这些下标连接形成的字符串。

<strong>示例 1：</strong>

<strong>输入：</strong>word1 = "vbcca", word2 = "abc"

<strong>输出：</strong>[0,1,2]

<strong>解释：</strong>

字典序最小的合法下标序列为 `[0, 1, 2]` ：

- 将 `word1[0]` 变为 `'a'` 。

- `word1[1]` 已经是 `'b'` 。

- `word1[2]` 已经是 `'c'` 。

<strong>示例 2：</strong>

<strong>输入：</strong>word1 = "bacdc", word2 = "abc"

<strong>输出：</strong>[1,2,4]

<strong>解释：</strong>

字典序最小的合法下标序列为 `[1, 2, 4]` ：

- `word1[1]` 已经是 `'a'` 。

- 将 `word1[2]` 变为 `'b'` 。

- `word1[4]` 已经是 `'c'` 。

<strong>示例 3：</strong>

<strong>输入：</strong>word1 = "aaaaaa", word2 = "aaabc"

<strong>输出：</strong>[]

<strong>解释：</strong>

没有合法的下标序列。

<strong>示例 4：</strong>

<strong>输入：</strong>word1 = "abc", word2 = "ab"

<strong>输出：</strong>[0,1]

<strong>提示：</strong>

- `1 <= word2.length < word1.length <= 3 * 10⁵`

- `word1` 和 `word2` 只包含小写英文字母。

## 二、思考过程

先抓住题目的对象与目标：**字典序最小的合法序列**。它被标记为「贪心、双指针、字符串、动态规划」，难度为「中等」。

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
    def validSequence(self, word1: str, word2: str) -> List[int]:
        n, m = len(word1), len(word2)
        suf = [0] * (n + 1)
        j = m - 1
        for i in range(n - 1, -1, -1):
            if j >= 0 and word1[i] == word2[j]:
                j -= 1
            suf[i] = m - 1 - j
        res = []
        p = 0
        used = False
        for i in range(n):
            if p == m:
                break
            if word1[i] == word2[p]:
                res.append(i)
                p += 1
            elif not used and suf[i + 1] >= m - p - 1:
                res.append(i)
                used = True
                p += 1
        return res if p == m else []

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 8 行：`for i in range(n - 1, -1, -1):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 25 行 `return res if p == m else []` |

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
    A["读题：字典序最小的合法序列"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

