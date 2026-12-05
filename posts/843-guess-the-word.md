---
title: "843. 猜猜这个单词"
problem_id: "843"
slug: "guess-the-word"
difficulty: "困难"
category: "字符串"
tags: ["Minimax", "数组", "数学", "字符串", "博弈论", "交互"]
language: "Python 3"
source: "https://leetcode.cn/problems/guess-the-word/"
generated: "2026-12-05"
---

# 843. 猜猜这个单词

> **难度**：困难　**主题**：Minimax · 数组 · 数学 · 字符串 · 博弈论 · 交互　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/guess-the-word/)

## 一、题意与约束

给你一个由 <strong>不同</strong> 字符串组成的单词列表 `words` ，其中 `words[i]` 长度均为 `6` 。`words` 中的一个单词将被选作秘密单词 `secret` 。

另给你一个辅助对象 `Master` ，你可以调用 `Master.guess(word)` 来猜单词，其中参数 `word` 长度为 6 且必须是 `words` 中的字符串。

`Master.guess(word)` 将会返回如下结果：

- 如果 `word` 不是 `words` 中的字符串，返回 `-1` ，或者

- 一个整数，表示你所猜测的单词 `word` 与 <strong>秘密单词</strong> `secret` 的准确匹配（值和位置同时匹配）的数目。

每组测试用例都会包含一个参数 `allowedGuesses` ，其中 `allowedGuesses` 是你可以调用 `Master.guess(word)` 的最大次数。

对于每组测试用例，在不超过允许猜测的次数的前提下，你应该调用 `Master.guess` 来猜出秘密单词。最终，你将会得到以下结果：

- 如果你调用 `Master.guess` 的次数大于 `allowedGuesses` 所限定的次数或者你没有用 `Master.guess` 猜到秘密单词，则得到 <strong>`"Either you took too many guesses, or you did not find the secret word."`。</strong>

- 如果你调用 `Master.guess` 猜到秘密单词，且调用 `Master.guess` 的次数小于或等于 `allowedGuesses` ，则得到 <strong>`"You guessed the secret word correctly."`。</strong>

生成的测试用例保证你可以利用某种合理的策略（而不是暴力）猜到秘密单词。

<strong>示例 1：</strong>

```
输入：secret = "acckzz", words = ["acckzz","ccbazz","eiowzz","abcczz"], allowedGuesses = 10
输出：You guessed the secret word correctly.
解释：
master.guess("aaaaaa") 返回 -1 ，因为 "aaaaaa" 不在 words 中。
master.guess("acckzz") 返回 6 ，因为 "acckzz" 是秘密单词 secret ，共有 6 个字母匹配。
master.guess("ccbazz") 返回 3 ，因为 "ccbazz" 共有 3 个字母匹配。
master.guess("eiowzz") 返回 2 ，因为 "eiowzz" 共有 2 个字母匹配。
master.guess("abcczz") 返回 4 ，因为 "abcczz" 共有 4 个字母匹配。
一共调用 5 次 master.guess ，其中一个为秘密单词，所以通过测试用例。
```

<strong>示例 2：</strong>

```
输入：secret = "hamada", words = ["hamada","khaled"], allowedGuesses = 10
输出：You guessed the secret word correctly.
解释：共有 2 个单词，且其中一个为秘密单词，可以通过测试用例。
```

<strong>提示：</strong>

- `1 <= words.length <= 100`

- `words[i].length == 6`

- `words[i]` 仅由小写英文字母组成

- `words` 中所有字符串 <strong>互不相同</strong>

- `secret` 存在于 `words` 中

- `10 <= allowedGuesses <= 30`

## 二、思考过程

先抓住题目的对象与目标：**猜猜这个单词**。它被标记为「Minimax、数组、数学、字符串」，难度为「困难」。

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
    def findSecretWord(self, words, master):
        wl=list(set(words))
        while wl:
            best=None; best_key=None
            for w in wl:
                cnt={}
                for v in wl:
                    m=sum(1 for x,y in zip(w,v) if x==y)
                    cnt[m]=cnt.get(m,0)+1
                key=max(cnt.values())
                if best_key is None or key<best_key:
                    best_key=key; best=w
            r=master.guess(best)
            if r==6: return
            wl=[v for v in wl if sum(1 for x,y in zip(best,v) if x==y)==r]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 4 行：`while wl:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 15 行 `if r==6: return` |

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
    A["读题：猜猜这个单词"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

