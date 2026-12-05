---
title: "1839. 所有元音按顺序排布的最长子字符串"
problem_id: "1839"
slug: "longest-substring-of-all-vowels-in-order"
difficulty: "中等"
category: "滑动窗口"
tags: ["字符串", "滑动窗口"]
language: "Python 3"
source: "https://leetcode.cn/problems/longest-substring-of-all-vowels-in-order/"
generated: "2026-12-05"
---

# 1839. 所有元音按顺序排布的最长子字符串

> **难度**：中等　**主题**：字符串 · 滑动窗口　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/longest-substring-of-all-vowels-in-order/)

## 一、题意与约束

当一个字符串满足如下条件时，我们称它是 <strong>美丽的</strong> ：

- 所有 5 个英文元音字母（`'a'` ，`'e'` ，`'i'` ，`'o'` ，`'u'`）都必须 <strong>至少</strong> 出现一次。

- 这些元音字母的顺序都必须按照 <strong>字典序</strong> 升序排布（也就是说所有的 `'a'` 都在 `'e'` 前面，所有的 `'e'` 都在 `'i'` 前面，以此类推）

比方说，字符串 `"aeiou"` 和 `"aaaaaaeiiiioou"` 都是 <strong>美丽的</strong> ，但是 `"uaeio"` ，`"aeoiu"` 和 `"aaaeeeooo"` <strong>不是美丽的</strong> 。

给你一个只包含英文元音字母的字符串 `word` ，请你返回 `word` 中 <strong>最长美丽子字符串的长度</strong> 。如果不存在这样的子字符串，请返回 `0` 。

<strong>子字符串</strong> 是字符串中一个连续的字符序列。

<strong>示例 1：</strong>

```
输入：word = "aeiaaioaaaaeiiiiouuuooaauuaeiu"
输出：13
解释：最长子字符串是 "aaaaeiiiiouuu" ，长度为 13 。
```

<strong>示例 2：</strong>

```
输入：word = "aeeeiiiioooauuuaeiou"
输出：5
解释：最长子字符串是 "aeiou" ，长度为 5 。
```

<strong>示例 3：</strong>

```
输入：word = "a"
输出：0
解释：没有美丽子字符串，所以返回 0 。
```

<strong>提示：</strong>

- `1 <= word.length <= 5 * 10⁵`

- `word` 只包含字符 `'a'`，`'e'`，`'i'`，`'o'` 和 `'u'` 。

## 二、思考过程

先抓住题目的对象与目标：**所有元音按顺序排布的最长子字符串**。它被标记为「字符串、滑动窗口」，难度为「中等」。

第一层思考：区间答案只依赖窗口内部状态。左右端点都单调向右，扩张时加入一个元素，收缩时移除一个元素，避免每次重算整个区间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **滑动窗口**。形式化建模如下：

窗口记为半开区间 $[l,r)$，维护不变量 $I(l,r)$。扩张时 $r\leftarrow r+1$，收缩时 $l\leftarrow l+1$。由于两个指针单调不减，总移动次数满足
$$\sum \Delta l+\sum \Delta r\le 2n,$$
因此整体是线性的。

![滑动窗口结构示意图](../assets/diagrams/window.svg)

*图：双指针窗口：左右端点单调右移。*

## 四、算法设计

1. 初始化左右指针与窗口状态
2. 右端扩张
3. 不合法时左端收缩
4. 每个合法窗口更新答案

## 五、代码实现

```python3
class Solution:
    def longestBeautifulSubstring(self, word):
        vow="aeiou"; idx=0; best=0; i=0; n=len(word)
        while i<n:
            if word[i]!='a': i+=1; continue
            j=i; cnt=1; prev='a'; ok=True
            j+=1
            while j<n:
                c=word[j]
                if c==prev: j+=1
                elif 'aeiou'.find(c)>'aeiou'.find(prev) and 'aeiou'.find(c)>=0:
                    cnt+=1; prev=c; j+=1
                else: break
            if cnt==5: best=max(best,j-i)
            i=j if j>i else i+1
        return best
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 4 行：`while i<n:` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 16 行 `return best` |

代码的骨架是“维护 滑动窗口 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

扩张保持“候选窗口”性质，收缩移除不再可行的左端；两指针单调，故不遗漏任何合法区间。

## 八、复杂度分析

- **时间**：O(n)（左右指针各单调移动一次）
- **空间**：O(1) 或 O(k)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 窗口收缩的停止条件
- 空窗口是否合法
- 重复元素对窗口状态的影响

## 十、算法地图

```mermaid
flowchart LR
    A["读题：所有元音按顺序排布的最长子字符串"] --> B["抽象：滑动窗口"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **滑动窗口** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

