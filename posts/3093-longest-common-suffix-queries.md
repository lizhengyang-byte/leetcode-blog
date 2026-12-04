---
title: "3093. 最长公共后缀查询"
problem_id: "3093"
slug: "longest-common-suffix-queries"
difficulty: "困难"
category: "树与递归"
tags: ["字典树", "数组", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/longest-common-suffix-queries/"
generated: "2026-12-04"
---

# 3093. 最长公共后缀查询

> **难度**：困难　**主题**：字典树 · 数组 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/longest-common-suffix-queries/)

## 一、题意与约束

给你两个字符串数组 `wordsContainer` 和 `wordsQuery` 。

对于每个 `wordsQuery[i]` ，你需要从 `wordsContainer` 中找到一个与 `wordsQuery[i]` 有 <strong>最长公共后缀</strong> 的字符串。如果 `wordsContainer` 中有两个或者更多字符串有最长公共后缀，那么答案为长度<strong>最短</strong> 的。如果有超过两个字符串有 <strong>相同</strong> 最短长度，那么答案为它们在 `wordsContainer` 中出现 <strong>更早</strong> 的一个。

请你返回一个整数数组<em></em>`ans` ，其中<em></em>`ans[i]`是<em></em>`wordsContainer`中与 `wordsQuery[i]` 有 <strong>最长公共后缀</strong> 字符串的下标。

<strong>示例 1：</strong>

<strong>输入：</strong>wordsContainer = ["abcd","bcd","xbcd"], wordsQuery = ["cd","bcd","xyz"]

<strong>输出：</strong>[1,1,1]

<strong>解释：</strong>

我们分别来看每一个 `wordsQuery[i]` ：

- 对于 `wordsQuery[0] = "cd"` ，`wordsContainer` 中有最长公共后缀 `"cd"` 的字符串下标分别为 0 ，1 和 2 。这些字符串中，答案是下标为 1 的字符串，因为它的长度为 3 ，是最短的字符串。

- 对于 `wordsQuery[1] = "bcd"` ，`wordsContainer` 中有最长公共后缀 `"bcd"` 的字符串下标分别为 0 ，1 和 2 。这些字符串中，答案是下标为 1 的字符串，因为它的长度为 3 ，是最短的字符串。

- 对于 `wordsQuery[2] = "xyz"` ，`wordsContainer` 中没有字符串跟它有公共后缀，所以最长公共后缀为 `""` ，下标为 0 ，1 和 2 的字符串都得到这一公共后缀。这些字符串中， 答案是下标为 1 的字符串，因为它的长度为 3 ，是最短的字符串。

<strong>示例 2：</strong>

<strong>输入：</strong>wordsContainer = ["abcdefgh","poiuygh","ghghgh"], wordsQuery = ["gh","acbfgh","acbfegh"]

<strong>输出：</strong>[2,0,2]

<strong>解释：</strong>

我们分别来看每一个 `wordsQuery[i]` ：

- 对于 `wordsQuery[0] = "gh"` ，`wordsContainer` 中有最长公共后缀 `"gh"` 的字符串下标分别为 0 ，1 和 2 。这些字符串中，答案是下标为 2 的字符串，因为它的长度为 6 ，是最短的字符串。

- 对于 `wordsQuery[1] = "acbfgh"` ，只有下标为 0 的字符串有最长公共后缀 `"fgh"` 。所以尽管下标为 2 的字符串是最短的字符串，但答案是 0 。

- 对于 `wordsQuery[2] = "acbfegh"` ，`wordsContainer` 中有最长公共后缀 `"gh"` 的字符串下标分别为 0 ，1 和 2 。这些字符串中，答案是下标为 2 的字符串，因为它的长度为 6 ，是最短的字符串。

<strong>提示：</strong>

- `1 <= wordsContainer.length, wordsQuery.length <= 10⁴`

- `1 <= wordsContainer[i].length <= 5 * 10³`

- `1 <= wordsQuery[i].length <= 5 * 10³`

- `wordsContainer[i]` 只包含小写英文字母。

- `wordsQuery[i]` 只包含小写英文字母。

- `wordsContainer[i].length` 的和至多为 `5 * 10⁵` 。

- `wordsQuery[i].length` 的和至多为 `5 * 10⁵` 。

## 二、思考过程

先抓住题目的对象与目标：**最长公共后缀查询**。它被标记为「字典树、数组、字符串」，难度为「困难」。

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
    def stringIndices(self, wordsContainer: List[str], wordsQuery: List[str]) -> List[int]:
        nxt = [[-1] * 26]
        best = [None]
        for idx, w in enumerate(wordsContainer):
            node = 0
            L = len(w)
            if best[0] is None or L < best[0][0]:
                best[0] = (L, idx)
            for ch in reversed(w):
                c = ord(ch) - 97
                if nxt[node][c] == -1:
                    nxt[node][c] = len(nxt)
                    nxt.append([-1] * 26)
                    best.append(None)
                node = nxt[node][c]
                cur = best[node]
                if cur is None or L < cur[0]:
                    best[node] = (L, idx)
        res = []
        for w in wordsQuery:
            node = 0
            ans = best[0][1]
            for ch in reversed(w):
                c = ord(ch) - 97
                if nxt[node][c] == -1:
                    break
                node = nxt[node][c]
                if best[node] is not None:
                    ans = best[node][1]
            res.append(ans)
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 6 行：`for idx, w in enumerate(wordsContainer):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 33 行 `return res` |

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
    A["读题：最长公共后缀查询"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

