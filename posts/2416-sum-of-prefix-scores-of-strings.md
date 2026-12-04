---
title: "2416. 字符串的前缀分数和"
problem_id: "2416"
slug: "sum-of-prefix-scores-of-strings"
difficulty: "困难"
category: "树与递归"
tags: ["字典树", "数组", "字符串", "计数"]
language: "Python 3"
source: "https://leetcode.cn/problems/sum-of-prefix-scores-of-strings/"
generated: "2026-12-04"
---

# 2416. 字符串的前缀分数和

> **难度**：困难　**主题**：字典树 · 数组 · 字符串 · 计数　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/sum-of-prefix-scores-of-strings/)

## 一、题意与约束

给你一个长度为 `n` 的数组 `words` ，该数组由 <strong>非空</strong> 字符串组成。

定义字符串 `term` 的 <strong>分数</strong> 等于以 `term` 作为 <strong>前缀</strong> 的 `words[i]` 的数目。

- 例如，如果 `words = ["a", "ab", "abc", "cab"]` ，那么 `"ab"` 的分数是 `2` ，因为 `"ab"` 是 `"ab"` 和 `"abc"` 的一个前缀。

返回一个长度为<em></em>`n` 的数组<em></em>`answer`<em></em>，其中<em></em>`answer[i]`<em></em>是<em></em>`words[i]` 的每个非空前缀的分数 <strong>总和</strong> <em>。</em>

<strong>注意：</strong>字符串视作它自身的一个前缀。

<strong>示例 1：</strong>

```
输入：words = ["abc","ab","bc","b"]
输出：[5,4,3,2]
解释：对应每个字符串的答案如下：
- "abc" 有 3 个前缀："a"、"ab" 和 "abc" 。
- 2 个字符串的前缀为 "a" ，2 个字符串的前缀为 "ab" ，1 个字符串的前缀为 "abc" 。
总计 answer[0] = 2 + 2 + 1 = 5 。
- "ab" 有 2 个前缀："a" 和 "ab" 。
- 2 个字符串的前缀为 "a" ，2 个字符串的前缀为 "ab" 。
总计 answer[1] = 2 + 2 = 4 。
- "bc" 有 2 个前缀："b" 和 "bc" 。
- 2 个字符串的前缀为 "b" ，1 个字符串的前缀为 "bc" 。 
总计 answer[2] = 2 + 1 = 3 。
- "b" 有 1 个前缀："b"。
- 2 个字符串的前缀为 "b" 。
总计 answer[3] = 2 。
```

<strong>示例 2：</strong>

```
输入：words = ["abcd"]
输出：[4]
解释：
"abcd" 有 4 个前缀 "a"、"ab"、"abc" 和 "abcd"。
每个前缀的分数都是 1 ，总计 answer[0] = 1 + 1 + 1 + 1 = 4 。
```

<strong>提示：</strong>

- `1 <= words.length <= 1000`

- `1 <= words[i].length <= 1000`

- `words[i]` 由小写英文字母组成

## 二、思考过程

先抓住题目的对象与目标：**字符串的前缀分数和**。它被标记为「字典树、数组、字符串、计数」，难度为「困难」。

第一层思考：树的结构天然递归：整棵树的答案由若干子树的答案组合而成。先定义子问题返回什么，再决定先序、后序或层序合并。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **树与递归**。形式化建模如下：

以 $u$ 为根的子树记为 $T(u)$。若子问题的解为 $F(u)$，常见合并式为
$$F(u)=\bigoplus_{v\in child(u)} F(v)\ \oplus\ val(u),$$
其中 $\oplus$ 依题意取和、最值或计数。递归深度等于树高 $h$，最坏 $h=n$。

![树与递归结构示意图](../assets/diagrams/tree.svg)

*图：子树分解：递归返回值合并为父节点答案。*

## 四、算法设计

1. 定义递归函数返回值
2. 处理空节点
3. 递归子树并合并
4. 返回当前子树答案

## 五、代码实现

```python3
class Solution:
    def sumPrefixScores(self, words):
        trie={}
        for w in words:
            node=trie
            for ch in w:
                if ch not in node: node[ch]=[{},0]
                node[ch][1]+=1
                node=node[ch][0]
        res=[]
        for w in words:
            node=trie; tot=0
            for ch in w:
                nxt=node[ch]; tot+=nxt[1]; node=nxt[0]
            res.append(tot)
        return res
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 4 行：`for w in words:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 16 行 `return res` |

代码的骨架是“维护 树与递归 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对树高归纳：叶子直接成立；若所有子树答案正确，则父节点按定义合并后正确。

## 八、复杂度分析

- **时间**：O(n)（每个节点访问常数次）或 O(n log n)
- **空间**：O(h) 递归栈，h 为树高

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空节点
- 单节点
- 递归深度与栈溢出

## 十、算法地图

```mermaid
flowchart LR
    A["读题：字符串的前缀分数和"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

