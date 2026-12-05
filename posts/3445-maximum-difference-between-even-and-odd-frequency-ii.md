---
title: "3445. 奇偶频次间的最大差值 II"
problem_id: "3445"
slug: "maximum-difference-between-even-and-odd-frequency-ii"
difficulty: "困难"
category: "滑动窗口"
tags: ["字符串", "枚举", "前缀和", "滑动窗口"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-difference-between-even-and-odd-frequency-ii/"
generated: "2026-12-05"
---

# 3445. 奇偶频次间的最大差值 II

> **难度**：困难　**主题**：字符串 · 枚举 · 前缀和 · 滑动窗口　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-difference-between-even-and-odd-frequency-ii/)

## 一、题意与约束

给你一个字符串 `s` 和一个整数 `k` 。请你找出 `s` 的子字符串 `subs` 中两个字符的出现频次之间的 <strong>最大</strong> 差值，`freq[a] - freq[b]` ，其中：

- `subs` 的长度 <strong>至少</strong> 为 `k` 。

- 字符 `a` 在 `subs` 中出现奇数次。

- 字符 `b` 在 `subs` 中出现非 0 偶数次。

返回 <strong>最大</strong> 差值。

<strong>注意</strong> ，`subs` 可以包含超过 2 个 <strong>互不相同</strong> 的字符。

<strong>子字符串</strong> 是字符串中的一个连续字符序列。

<strong>示例 1：</strong>

<strong>输入：</strong>s = "12233", k = 4

<strong>输出：</strong>-1

<strong>解释：</strong>

对于子字符串 `"12233"` ，`'1'` 的出现次数是 1 ，`'3'` 的出现次数是 2 。差值是 `1 - 2 = -1` 。

<strong>示例 2：</strong>

<strong>输入：</strong>s = "1122211", k = 3

<strong>输出：</strong>1

<strong>解释：</strong>

对于子字符串 `"11222"` ，`'2'` 的出现次数是 3 ，`'1'` 的出现次数是 2 。差值是 `3 - 2 = 1` 。

<strong>示例 3：</strong>

<strong>输入：</strong>s = "110", k = 3

<strong>输出：</strong>-1

<strong>提示：</strong>

- `3 <= s.length <= 3 * 10⁴`

- `s` 仅由数字 `'0'` 到 `'4'` 组成。

- 输入保证至少存在一个子字符串是由一个出现奇数次的字符和一个出现偶数次的字符组成。

- `1 <= k <= s.length`

## 二、思考过程

先抓住题目的对象与目标：**奇偶频次间的最大差值 II**。它被标记为「字符串、枚举、前缀和、滑动窗口」，难度为「困难」。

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
from typing import List

class Solution:
    def maxDifference(self, s: str, k: int) -> int:
        n = len(s)
        chars = '01234'
        INF = 10**9
        ans = -10**9
        for a in chars:
            for b in chars:
                if a == b:
                    continue
                pa = [0] * (n + 1)
                pb = [0] * (n + 1)
                for i, ch in enumerate(s):
                    pa[i + 1] = pa[i] + (ch == a)
                    pb[i + 1] = pb[i] + (ch == b)
                size = n + 2
                trees = [[INF] * (size + 1) for _ in range(4)]
                def upd(t, pos, val):
                    i = pos + 1
                    tr = trees[t]
                    while i <= size:
                        if val < tr[i]:
                            tr[i] = val
                        i += i & -i
                def qry(t, pos):
                    if pos < 0:
                        return INF
                    i = pos + 1
                    tr = trees[t]
                    res = INF
                    while i > 0:
                        if tr[i] < res:
                            res = tr[i]
                        i -= i & -i
                    return res
                for r in range(1, n + 1):
                    l = r - k
                    if l >= 0:
                        st = ((pa[l] & 1) << 1) | (pb[l] & 1)
                        upd(st, pb[l], pa[l] - pb[l])
                    if r >= k:
                        st = (((pa[r] & 1) ^ 1) << 1) | (pb[r] & 1)
                        m = qry(st, pb[r] - 1)
                        if m < INF:
                            v = (pa[r] - pb[r]) - m
                            if v > ans:
                                ans = v
        return ans if ans > -10**9 else -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 9 行：`for a in chars:` |
| 分支 | 9 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 29 行 `return INF`；第 37 行 `return res` |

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
    A["读题：奇偶频次间的最大差值 II"] --> B["抽象：滑动窗口"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **滑动窗口** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

