---
title: "1048. 最长字符串链"
problem_id: "1048"
slug: "longest-string-chain"
difficulty: "中等"
category: "动态规划"
tags: ["数组", "哈希表", "双指针", "字符串", "动态规划", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/longest-string-chain/"
generated: "2026-12-05"
---

# 1048. 最长字符串链

> **难度**：中等　**主题**：数组 · 哈希表 · 双指针 · 字符串 · 动态规划 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/longest-string-chain/)

## 一、题意与约束

给出一个单词数组 `words` ，其中每个单词都由小写英文字母组成。

如果我们可以 <strong>不改变其他字符的顺序</strong>，在 `word<sub>A</sub>` 的任何地方添加 <strong>恰好一个</strong> 字母使其变成 `word<sub>B</sub>` ，那么我们认为 `word<sub>A</sub>` 是 `word<sub>B</sub>` 的 <strong>前身</strong> 。

- 例如，`"abc"` 是 `"abac"` 的 <strong>前身</strong> ，而 `"cba"` 不是 `"bcad"` 的 <strong>前身</strong>

<strong>词链</strong>是单词 `[word_1, word_2, ..., word_k]` 组成的序列，`k >= 1`，其中 `word<sub>1</sub>` 是 `word<sub>2</sub>` 的前身，`word<sub>2</sub>` 是 `word<sub>3</sub>` 的前身，依此类推。一个单词通常是 `k == 1` 的 <strong>单词链</strong> 。

从给定单词列表 `words` 中选择单词组成词链，返回 词链的 <strong>最长可能长度</strong> 。

<strong>示例 1：</strong>

```
输入：words = ["a","b","ba","bca","bda","bdca"]
输出：4
解释：最长单词链之一为 ["a","ba","bda","bdca"]
```

<strong>示例 2:</strong>

```
输入：words = ["xbc","pcxbcf","xb","cxbc","pcxbc"]
输出：5
解释：所有的单词都可以放入单词链 ["xb", "xbc", "cxbc", "pcxbc", "pcxbcf"].
```

<strong>示例 3:</strong>

```
输入：words = ["abcd","dbqca"]
输出：1
解释：字链["abcd"]是最长的字链之一。
["abcd"，"dbqca"]不是一个有效的单词链，因为字母的顺序被改变了。
```

<strong>提示：</strong>

- `1 <= words.length <= 1000`

- `1 <= words[i].length <= 16`

- `words[i]` 仅由小写英文字母组成。

## 二、思考过程

先抓住题目的对象与目标：**最长字符串链**。它被标记为「数组、哈希表、双指针、字符串」，难度为「中等」。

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
    def longestStrChain(self, words):
        words.sort(key=len)
        dp = {}
        ans = 1
        for w in words:
            dp[w] = 1
            for i in range(len(w)):
                prev = w[:i] + w[i + 1:]
                if prev in dp:
                    dp[w] = max(dp[w], dp[prev] + 1)
            ans = max(ans, dp[w])
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 6 行：`for w in words:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引 |
| 返回 | 第 13 行 `return ans` |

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
    A["读题：最长字符串链"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

