---
title: "1255. 得分最高的单词集合"
problem_id: "1255"
slug: "maximum-score-words-formed-by-letters"
difficulty: "困难"
category: "动态规划"
tags: ["位运算", "数组", "哈希表", "字符串", "动态规划", "回溯", "位掩码", "计数"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-score-words-formed-by-letters/"
generated: "2026-12-05"
---

# 1255. 得分最高的单词集合

> **难度**：困难　**主题**：位运算 · 数组 · 哈希表 · 字符串 · 动态规划 · 回溯 · 位掩码 · 计数　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-score-words-formed-by-letters/)

## 一、题意与约束

你将会得到一份单词表 `words`，一个字母表 `letters` （可能会有重复字母），以及每个字母对应的得分情况表 `score`。

请你帮忙计算玩家在单词拼写游戏中所能获得的「最高得分」：能够由 `letters` 里的字母拼写出的 <strong>任意</strong> 属于 `words` 单词子集中，分数最高的单词集合的得分。

单词拼写游戏的规则概述如下：

- 玩家需要用字母表 `letters` 里的字母来拼写单词表 `words` 中的单词。

- 可以只使用字母表 `letters` 中的部分字母，但是每个字母最多被使用一次。

- 单词表 `words` 中每个单词只能计分（使用）一次。

- 根据字母得分情况表`score`，字母 `'a'`, `'b'`, `'c'`, ... , `'z'` 对应的得分分别为 `score[0]`, `score[1]`, ..., `score[25]`。

- 本场游戏的「得分」是指：玩家所拼写出的单词集合里包含的所有字母的得分之和。

<strong>示例 1：</strong>

```
输入：words = ["dog","cat","dad","good"], letters = ["a","a","c","d","d","d","g","o","o"], score = [1,0,9,5,0,0,3,0,0,0,0,0,0,0,2,0,0,0,0,0,0,0,0,0,0,0]
输出：23
解释：
字母得分为 a=1, c=9, d=5, g=3, o=2
使用给定的字母表 letters，我们可以拼写单词 "dad" (5+1+5)和 "good" (3+2+2+5)，得分为 23 。
而单词 "dad" 和 "dog" 只能得到 21 分。
```

<strong>示例 2：</strong>

```
输入：words = ["xxxz","ax","bx","cx"], letters = ["z","a","b","c","x","x","x"], score = [4,4,4,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,5,0,10]
输出：27
解释：
字母得分为 a=4, b=4, c=4, x=5, z=10
使用给定的字母表 letters，我们可以组成单词 "ax" (4+5)， "bx" (4+5) 和 "cx" (4+5) ，总得分为 27 。
单词 "xxxz" 的得分仅为 25 。
```

<strong>示例 3：</strong>

```
输入：words = ["leetcode"], letters = ["l","e","t","c","o","d"], score = [0,0,1,1,1,0,0,0,0,0,0,1,0,0,1,0,0,0,0,1,0,0,0,0,0,0]
输出：0
解释：
字母 "e" 在字母表 letters 中只出现了一次，所以无法组成单词表 words 中的单词。
```

<strong>提示：</strong>

- `1 <= words.length <= 14`

- `1 <= words[i].length <= 15`

- `1 <= letters.length <= 100`

- `letters[i].length == 1`

- `score.length == 26`

- `0 <= score[i] <= 10`

- `words[i]` 和 `letters[i]` 只包含小写的英文字母。

## 二、思考过程

先抓住题目的对象与目标：**得分最高的单词集合**。它被标记为「位运算、数组、哈希表、字符串」，难度为「困难」。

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
    def maxScoreWords(self, words, letters, score):
        from collections import Counter
        avail = Counter(letters)
        self.best = 0
        def dfs(i, used, total):
            self.best = max(self.best, total)
            for j in range(i, len(words)):
                w = words[j]
                need = Counter(w)
                ok = all(used[c] >= need[c] for c in need)
                if ok:
                    for c in need:
                        used[c] -= need[c]
                    add = sum(score[ord(c) - 97] * need[c] for c in need)
                    dfs(j + 1, used, total + add)
                    for c in need:
                        used[c] += need[c]
        dfs(0, avail, 0)
        return self.best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 8 行：`for j in range(i, len(words)):` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 搜索函数展开状态空间 |
| 返回 | 第 20 行 `return self.best` |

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
    A["读题：得分最高的单词集合"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

