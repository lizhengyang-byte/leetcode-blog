---
title: "2901. 最长相邻不相等子序列 II"
problem_id: "2901"
slug: "longest-unequal-adjacent-groups-subsequence-ii"
difficulty: "中等"
category: "动态规划"
tags: ["数组", "字符串", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/longest-unequal-adjacent-groups-subsequence-ii/"
generated: "2026-12-05"
---

# 2901. 最长相邻不相等子序列 II

> **难度**：中等　**主题**：数组 · 字符串 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/longest-unequal-adjacent-groups-subsequence-ii/)

## 一、题意与约束

给定一个字符串数组 `words` ，和一个数组 `groups` ，两个数组长度都是 `n` 。

两个长度相等字符串的 <strong>汉明距离</strong> 定义为对应位置字符 <strong>不同</strong> 的数目。

你需要从下标 `[0, 1, ..., n - 1]` 中选出一个 <strong>最长子序列</strong> ，将这个子序列记作长度为 `k` 的 `[i<sub>0</sub>, i<sub>1</sub>, ..., i<sub>k - 1</sub>]` ，它需要满足以下条件：

- <strong>相邻</strong> 下标对应的 `groups` 值 <strong>不同</strong>。即，对于所有满足 `0 < j + 1 < k` 的 `j` 都有 `groups[i<sub>j</sub>] != groups[i<sub>j + 1</sub>]` 。

- 对于所有 `0 < j + 1 < k` 的下标 `j` ，都满足 `words[i<sub>j</sub>]` 和 `words[i<sub>j + 1</sub>]` 的长度 <strong>相等</strong> ，且两个字符串之间的 <strong>汉明距离</strong> 为 `1` 。

请你返回一个字符串数组，它是下标子序列 <strong>依次</strong> 对应 `words` 数组中的字符串连接形成的字符串数组。如果有多个答案，返回任意一个。

<strong>子序列</strong> 指的是从原数组中删掉一些（也可能一个也不删掉）元素，剩余元素不改变相对位置得到的新的数组。

<strong>注意：</strong>`words` 中的字符串长度可能 <strong>不相等</strong> 。

<strong>示例 1：</strong>

```
输入：words = ["bab","dab","cab"], groups = [1,2,2]
输出：["bab","cab"]
解释：一个可行的子序列是 [0,2] 。
- groups[0] != groups[2]
- words[0].length == words[2].length 且它们之间的汉明距离为 1 。
所以一个可行的答案是 [words[0],words[2]] = ["bab","cab"] 。
另一个可行的子序列是 [0,1] 。
- groups[0] != groups[1]
- words[0].length = words[1].length 且它们之间的汉明距离为 1 。
所以另一个可行的答案是 [words[0],words[1]] = ["bab","dab"] 。
符合题意的最长子序列的长度为 2 。
```

<strong>示例 2：</strong>

```
输入：words = ["a","b","c","d"], groups = [1,2,3,4]
输出：["a","b","c","d"]
解释：我们选择子序列 [0,1,2,3] 。
它同时满足两个条件。
所以答案为 [words[0],words[1],words[2],words[3]] = ["a","b","c","d"] 。
它是所有下标子序列里最长且满足所有条件的。
所以它是唯一的答案。
```

<strong>提示：</strong>

- `1 <= n == words.length == groups.length <= 1000`

- `1 <= words[i].length <= 10`

- `1 <= groups[i] <= n`

- `words` 中的字符串 <strong>互不相同</strong> 。

- `words[i]` 只包含小写英文字母。

## 二、思考过程

先抓住题目的对象与目标：**最长相邻不相等子序列 II**。它被标记为「数组、字符串、动态规划」，难度为「中等」。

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
    def getWordsInLongestSubsequence(self, words: List[str], groups: List[int]) -> List[str]:
        n = len(words)
        dp = [1] * n
        prev = [-1] * n

        def ham(a, b):
            if len(a) != len(b):
                return 2
            return sum(x != y for x, y in zip(a, b))

        for i in range(n):
            for j in range(i):
                if groups[j] != groups[i] and ham(words[j], words[i]) == 1:
                    if dp[j] + 1 > dp[i]:
                        dp[i] = dp[j] + 1
                        prev[i] = j
        k = max(range(n), key=lambda i: dp[i])
        out = []
        while k != -1:
            out.append(words[k])
            k = prev[k]
        return out[::-1]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 10 行：`return sum(x != y for x, y in zip(a, b))` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 9 行 `return 2`；第 10 行 `return sum(x != y for x, y in zip(a, b))` |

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
    A["读题：最长相邻不相等子序列 II"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

