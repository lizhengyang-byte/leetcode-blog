---
title: "3298. 统计重新排列后包含另一个字符串的子字符串数目 II"
problem_id: "3298"
slug: "count-substrings-that-can-be-rearranged-to-contain-a-string-ii"
difficulty: "困难"
category: "滑动窗口"
tags: ["哈希表", "字符串", "滑动窗口"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-substrings-that-can-be-rearranged-to-contain-a-string-ii/"
generated: "2026-12-05"
---

# 3298. 统计重新排列后包含另一个字符串的子字符串数目 II

> **难度**：困难　**主题**：哈希表 · 字符串 · 滑动窗口　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-substrings-that-can-be-rearranged-to-contain-a-string-ii/)

## 一、题意与约束

给你两个字符串 `word1` 和 `word2` 。

如果一个字符串 `x` 重新排列后，`word2` 是重排字符串的 前缀 ，那么我们称字符串 `x` 是 <strong>合法的</strong> 。

请你返回 `word1` 中 <strong>合法</strong> 子字符串 的数目。

<strong>注意</strong> ，这个问题中的内存限制比其他题目要 <strong>小</strong> ，所以你 <strong>必须</strong> 实现一个线性复杂度的解法。

<strong>示例 1：</strong>

<strong>输入：</strong>word1 = "bcca", word2 = "abc"

<strong>输出：</strong>1

<strong>解释：</strong>

唯一合法的子字符串是 `"bcca"` ，可以重新排列得到 `"abcc"` ，`"abc"` 是它的前缀。

<strong>示例 2：</strong>

<strong>输入：</strong>word1 = "abcabc", word2 = "abc"

<strong>输出：</strong>10

<strong>解释：</strong>

除了长度为 1 和 2 的所有子字符串都是合法的。

<strong>示例 3：</strong>

<strong>输入：</strong>word1 = "abcabc", word2 = "aaabc"

<strong>输出：</strong>0

<strong>解释：</strong>

- `1 <= word1.length <= 10⁶`

- `1 <= word2.length <= 10⁴`

- `word1` 和 `word2` 都只包含小写英文字母。

## 二、思考过程

先抓住题目的对象与目标：**统计重新排列后包含另一个字符串的子字符串数目 II**。它被标记为「哈希表、字符串、滑动窗口」，难度为「困难」。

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
    def validSubstringCount(self, word1: str, word2: str) -> int:
        need = [0] * 26
        for ch in word2:
            need[ord(ch) - 97] += 1
        cnt = [0] * 26
        sat = sum(1 for i in range(26) if need[i] == 0)
        n = len(word1)
        r = 0
        ans = 0
        for l in range(n):
            while r < n and sat < 26:
                c = ord(word1[r]) - 97
                cnt[c] += 1
                if cnt[c] == need[c]:
                    sat += 1
                r += 1
            if sat == 26:
                ans += n - r + 1
            c = ord(word1[l]) - 97
            if cnt[c] == need[c]:
                sat -= 1
            cnt[c] -= 1
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 5 行：`for ch in word2:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 25 行 `return ans` |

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
    A["读题：统计重新排列后包含另一个字符串的子字符串数目 II"] --> B["抽象：滑动窗口"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **滑动窗口** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

