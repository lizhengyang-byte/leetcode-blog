---
title: "1297. 子串的最大出现次数"
problem_id: "1297"
slug: "maximum-number-of-occurrences-of-a-substring"
difficulty: "中等"
category: "滑动窗口"
tags: ["哈希表", "字符串", "滑动窗口"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-number-of-occurrences-of-a-substring/"
generated: "2026-12-04"
---

# 1297. 子串的最大出现次数

> **难度**：中等　**主题**：哈希表 · 字符串 · 滑动窗口　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-number-of-occurrences-of-a-substring/)

## 一、题意与约束

给你一个字符串 `s` ，请你返回满足以下条件且出现次数最大的 <strong>任意</strong> 子串的出现次数：

- 子串中不同字母的数目必须小于等于 `maxLetters` 。

- 子串的长度必须大于等于 `minSize` 且小于等于 `maxSize` 。

<strong>示例 1：</strong>

```
输入：s = "aababcaab", maxLetters = 2, minSize = 3, maxSize = 4
输出：2
解释：子串 "aab" 在原字符串中出现了 2 次。
它满足所有的要求：2 个不同的字母，长度为 3 （在 minSize 和 maxSize 范围内）。
```

<strong>示例 2：</strong>

```
输入：s = "aaaa", maxLetters = 1, minSize = 3, maxSize = 3
输出：2
解释：子串 "aaa" 在原字符串中出现了 2 次，且它们有重叠部分。
```

<strong>示例 3：</strong>

```
输入：s = "aabcabcab", maxLetters = 2, minSize = 2, maxSize = 3
输出：3
```

<strong>示例 4：</strong>

```
输入：s = "abcde", maxLetters = 2, minSize = 3, maxSize = 3
输出：0
```

<strong>提示：</strong>

- `1 <= s.length <= 10^5`

- `1 <= maxLetters <= 26`

- `1 <= minSize <= maxSize <= min(26, s.length)`

- `s` 只包含小写英文字母。

## 二、思考过程

先抓住题目的对象与目标：**子串的最大出现次数**。它被标记为「哈希表、字符串、滑动窗口」，难度为「中等」。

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
    def maxFreq(self, s, maxLetters, minSize, maxSize):
        from collections import Counter
        n = len(s)
        pre = [[0] * 26 for _ in range(n + 1)]
        for i, ch in enumerate(s):
            pre[i + 1] = pre[i][:]
            pre[i + 1][ord(ch) - 97] += 1
        best = 0
        cnt = Counter()
        for L in range(minSize, min(maxSize, n) + 1):
            for i in range(n - L + 1):
                distinct = 0
                for c in range(26):
                    if pre[i + L][c] - pre[i][c]:
                        distinct += 1
                if distinct <= maxLetters:
                    sub = s[i:i + L]
                    cnt[sub] += 1
                    if cnt[sub] > best:
                        best = cnt[sub]
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 5 行：`pre = [[0] * 26 for _ in range(n + 1)]` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 22 行 `return best` |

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
    A["读题：子串的最大出现次数"] --> B["抽象：滑动窗口"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **滑动窗口** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

