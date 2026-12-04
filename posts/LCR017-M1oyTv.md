---
title: "LCR 017. 最小覆盖子串"
problem_id: "LCR 017"
slug: "M1oyTv"
difficulty: "困难"
category: "滑动窗口"
tags: ["哈希表", "字符串", "滑动窗口"]
language: "Python 3"
source: "https://leetcode.cn/problems/M1oyTv/"
generated: "2026-12-04"
---

# LCR 017. 最小覆盖子串

> **难度**：困难　**主题**：哈希表 · 字符串 · 滑动窗口　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/M1oyTv/)

## 一、题意与约束

给定两个字符串 `s` 和 `t` 。返回 `s` 中包含 `t` 的所有字符的最短子字符串。如果 `s` 中不存在符合条件的子字符串，则返回空字符串 `""` 。

如果 `s` 中存在多个符合条件的子字符串，返回任意一个。

<strong>注意：</strong>对于 `t` 中重复字符，我们寻找的子字符串中该字符数量必须不少于 `t` 中该字符数量。

<strong>示例 1：</strong>

```
输入：s = "ADOBECODEBANC", t = "ABC"
输出："BANC" 
解释：最短子字符串 "BANC" 包含了字符串 t 的所有字符 'A'、'B'、'C'
```

<strong>示例 2：</strong>

```
输入：s = "a", t = "a"
输出："a"
```

<strong>示例 3：</strong>

```
输入：s = "a", t = "aa"
输出：""
解释：t 中两个字符 'a' 均应包含在 s 的子串中，因此没有符合条件的子字符串，返回空字符串。
```

<strong>提示：</strong>

- `1 <= s.length, t.length <= 10⁵`

- `s` 和 `t` 由英文字母组成

<strong>进阶：</strong>你能设计一个在 `o(n)` 时间内解决此问题的算法吗？

注意：本题与主站 76 题相似（本题答案不唯一）：[https://leetcode.cn/problems/minimum-window-substring/](https://leetcode.cn/problems/minimum-window-substring/)

## 二、思考过程

先抓住题目的对象与目标：**最小覆盖子串**。它被标记为「哈希表、字符串、滑动窗口」，难度为「困难」。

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
import collections
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = collections.Counter(t)
        missing = len(t)
        best = (0, 0); bestlen = len(s) + 1
        l = 0
        for r, c in enumerate(s):
            if need[c] > 0:
                missing -= 1
            need[c] -= 1
            while missing == 0:
                if r - l + 1 < bestlen:
                    bestlen = r - l + 1
                    best = (l, r)
                need[s[l]] += 1
                if need[s[l]] > 0:
                    missing += 1
                l += 1
        return s[best[0]:best[1]+1] if bestlen <= len(s) else ""

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 8 行：`for r, c in enumerate(s):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 20 行 `return s[best[0]:best[1]+1] if bestlen <= len(s) else ""` |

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
    A["读题：最小覆盖子串"] --> B["抽象：滑动窗口"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **滑动窗口** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

