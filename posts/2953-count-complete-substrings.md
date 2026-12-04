---
title: "2953. 统计完全子字符串"
problem_id: "2953"
slug: "count-complete-substrings"
difficulty: "困难"
category: "滑动窗口"
tags: ["哈希表", "字符串", "滑动窗口"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-complete-substrings/"
generated: "2026-12-04"
---

# 2953. 统计完全子字符串

> **难度**：困难　**主题**：哈希表 · 字符串 · 滑动窗口　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-complete-substrings/)

## 一、题意与约束

给你一个字符串 `word` 和一个整数 `k` 。

如果 `word` 的一个子字符串 `s` 满足以下条件，我们称它是 <strong>完全字符串：</strong>

- `s` 中每个字符 <strong>恰好</strong> 出现 `k` 次。

- 相邻字符在字母表中的顺序 <strong>至多</strong> 相差 `2` 。也就是说，`s` 中两个相邻字符 `c1` 和 `c2` ，它们在字母表中的位置相差<strong>至多</strong> 为 `2` 。

请你返回 `word` 中 <strong>完全</strong> 子字符串的数目。

<strong>子字符串</strong> 指的是一个字符串中一段连续 <strong>非空</strong> 的字符序列。

<strong>示例 1：</strong>

```
输入：word = "igigee", k = 2
输出：3
解释：完全子字符串需要满足每个字符恰好出现 2 次，且相邻字符相差至多为 2 ：igigee, igigee, igigee 。
```

<strong>示例 2：</strong>

```
输入：word = "aaabbbccc", k = 3
输出：6
解释：完全子字符串需要满足每个字符恰好出现 3 次，且相邻字符相差至多为 2 ：aaabbbccc, aaabbbccc, aaabbbccc, aaabbbccc, aaabbbccc, aaabbbccc 。
```

<strong>提示：</strong>

- `1 <= word.length <= 10⁵`

- `word` 只包含小写英文字母。

- `1 <= k <= word.length`

## 二、思考过程

先抓住题目的对象与目标：**统计完全子字符串**。它被标记为「哈希表、字符串、滑动窗口」，难度为「困难」。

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
    def countCompleteSubstrings(self, word: str, k: int) -> int:
        n = len(word)
        ans = 0
        start = 0
        def count_seg(a, b):
            m = b - a
            res = 0
            for d in range(1, 27):
                w = d * k
                if w > m:
                    break
                cnt = [0] * 26
                good = 0
                for i in range(a, a + w):
                    c = ord(word[i]) - 97
                    if cnt[c] == k:
                        good -= 1
                    cnt[c] += 1
                    if cnt[c] == k:
                        good += 1
                if good == d:
                    res += 1
                for i in range(a + w, b):
                    c = ord(word[i]) - 97
                    if cnt[c] == k:
                        good -= 1
                    cnt[c] += 1
                    if cnt[c] == k:
                        good += 1
                    o = ord(word[i - w]) - 97
                    if cnt[o] == k:
                        good -= 1
                    cnt[o] -= 1
                    if cnt[o] == k:
                        good += 1
                    if good == d:
                        res += 1
            return res
        for i in range(1, n + 1):
            if i == n or abs(ord(word[i]) - ord(word[i-1])) > 2:
                ans += count_seg(start, i)
                start = i
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 9 行：`for d in range(1, 27):` |
| 分支 | 10 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 39 行 `return res`；第 44 行 `return ans` |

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
    A["读题：统计完全子字符串"] --> B["抽象：滑动窗口"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **滑动窗口** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

