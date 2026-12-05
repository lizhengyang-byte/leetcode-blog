---
title: "2746. 字符串连接删减字母"
problem_id: "2746"
slug: "decremental-string-concatenation"
difficulty: "中等"
category: "动态规划"
tags: ["数组", "字符串", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/decremental-string-concatenation/"
generated: "2026-12-05"
---

# 2746. 字符串连接删减字母

> **难度**：中等　**主题**：数组 · 字符串 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/decremental-string-concatenation/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始的数组 `words` ，它包含 `n` 个字符串。

定义 <strong>连接</strong> 操作 `join(x, y)` 表示将字符串 `x` 和 `y` 连在一起，得到 `xy` 。如果 `x` 的最后一个字符与 `y` 的第一个字符相等，连接后两个字符中的一个会被 <strong>删除</strong> 。

比方说 `join("ab", "ba") = "aba"` ， `join("ab", "cde") = "abcde"` 。

你需要执行 `n - 1` 次 <strong>连接</strong> 操作。令 `str<sub>0</sub>= words[0]` ，从 `i = 1` 直到 `i = n - 1` ，对于第 `i` 个操作，你可以执行以下操作之一：

- 令 `str<sub>i</sub>= join(str<sub>i - 1</sub>, words[i])`

- 令 `str<sub>i</sub>= join(words[i], str<sub>i - 1</sub>)`

你的任务是使 `str<sub>n - 1</sub>` 的长度<strong>最小</strong>。

请你返回一个整数，表示 `str<sub>n - 1</sub>` 的最小长度。

<strong>示例 1：</strong>

```
输入：words = ["aa","ab","bc"]
输出：4
解释：这个例子中，我们按以下顺序执行连接操作，得到 str2 的最小长度：
str0 = "aa"
str1 = join(str0, "ab") = "aab"
str2 = join(str1, "bc") = "aabc" 
str2 的最小长度为 4 。
```

<strong>示例 2：</strong>

```
输入：words = ["ab","b"]
输出：2
解释：这个例子中，str0 = "ab"，可以得到两个不同的 str1：
join(str0, "b") = "ab" 或者 join("b", str0) = "bab" 。
第一个字符串 "ab" 的长度最短，所以答案为 2 。
```

<strong>示例 3：</strong>

```
输入：words = ["aaa","c","aba"]
输出：6
解释：这个例子中，我们按以下顺序执行连接操作，得到 str2 的最小长度：
str0 = "aaa"
str1 = join(str0, "c") = "aaac"
str2 = join("aba", str1) = "abaaac"
str2 的最小长度为 6 。
```

<strong>提示：</strong>

- `1 <= words.length <= 1000`

- `1 <= words[i].length <= 50`

- `words[i]` 中只包含小写英文字母。

## 二、思考过程

先抓住题目的对象与目标：**字符串连接删减字母**。它被标记为「数组、字符串、动态规划」，难度为「中等」。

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
    def minimizeConcatenatedLength(self, words: List[str]) -> int:
        dp = {(words[0][0], words[0][-1]): len(words[0])}
        for w in words[1:]:
            a, b, L = w[0], w[-1], len(w)
            nd = {}
            for (f, l), ln in dp.items():
                k1 = (f, b)
                nd[k1] = min(nd.get(k1, 10**9), ln + L - (1 if l == a else 0))
                k2 = (a, l)
                nd[k2] = min(nd.get(k2, 10**9), ln + L - (1 if b == f else 0))
            dp = nd
        return min(dp.values())

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 4 行：`for w in words[1:]:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引 |
| 返回 | 第 13 行 `return min(dp.values())` |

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
    A["读题：字符串连接删减字母"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

