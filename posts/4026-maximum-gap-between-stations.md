---
title: "4026. 工位的最大间隔"
problem_id: "4026"
slug: "maximum-gap-between-stations"
difficulty: "中等"
category: "字符串"
tags: ["贪心", "双指针", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-gap-between-stations/"
generated: "2026-12-05"
---

# 4026. 工位的最大间隔

> **难度**：中等　**主题**：贪心 · 双指针 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-gap-between-stations/)

## 一、题意与约束

给你两个长度分别为 `n` 和 `m` 的字符串 `skill` 和 `station`。

`skill[i]` 表示工人 `i` 的技能，`station[j]` 表示工位 `j` 所支持的技能。

你必须将<strong>每一名</strong>工人分配到一个<strong>互不相同</strong>的工位。令 `j<sub>i</sub>` 表示分配给工人 `i` 的工位下标。有效的分配方案必须满足：

- 对于每个 `0 <= i < n`，都有 `station[j<sub>i</sub>] == skill[i]`。

- 按照工人的顺序，分配的工位下标必须<strong>严格</strong>递增，即 `j<sub>0</sub>< j<sub>1</sub>< ... < j<sub>n - 1</sub>`。

分配方案的<strong>间隔</strong>是分配给两名<strong>相邻</strong>工人的工位下标之间的<strong>最大差值</strong>。换句话说，它等于所有 `1 <= i < n` 中 `j<sub>i</sub>- j<sub>i - 1</sub>` 的最大值。

如果只有一名工人，则间隔为 0。

返回所有有效分配方案中可能得到的<strong>最大</strong>间隔。题目保证<strong>至少</strong>存在一种有效的分配方案。

<strong>示例 1：</strong>

<strong>输入：</strong> skill = "aa", station = "aaaa"

<strong>输出：</strong> 3

<strong>解释：</strong>

- 必须将两名工人分配到两个不同的 `'a'` 工位。

- 将他们分配到工位 `[0, 3]`，得到的间隔为 3。

<strong>示例 2：</strong>

<strong>输入：</strong> skill = "xyz", station = "xyzz"

<strong>输出：</strong> 2

<strong>解释：</strong>

- 将工人 0 分配到工位 `j = 0`，将工人 1 分配到工位 `j = 1`。

- 为了最大化间隔，将工人 2 分配到工位 `j = 3`。

- 由此得到分配方案 `[0, 1, 3]`，相邻工位下标的差值为 `[1, 2]`，因此间隔为 2。

<strong>示例 3：</strong>

<strong>输入：</strong> skill = "cbc", station = "cbcdbc"

<strong>输出：</strong> 4

<strong>解释：</strong>

- 将工人 0 分配到工位 `j = 0`，将工人 1 分配到工位 `j = 1`。

- 为了最大化间隔，将工人 2 分配到工位 `j = 5`。

- 由此得到分配方案 `[0, 1, 5]`，相邻工位下标的差值为 `[1, 4]`，因此间隔为 4。

<strong>提示：</strong>

- `skill.length == n`

- `station.length == m`

- `1 <= n <= m <= 10⁵`

- `skill` 和 `station` 仅由小写英文字母组成。

- 题目保证所有工人都存在一种有效的分配方案。

## 二、思考过程

先抓住题目的对象与目标：**工位的最大间隔**。它被标记为「贪心、双指针、字符串」，难度为「中等」。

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
    def maximumGap(self, skill: str, station: str) -> int:
        n = len(skill)
        m = len(station)
        if n == 1:
            return 0
        f = [0] * n
        j = 0
        for i in range(n):
            while station[j] != skill[i]:
                j += 1
            f[i] = j
            j += 1
        b = [0] * n
        j = m - 1
        for i in range(n - 1, -1, -1):
            while station[j] != skill[i]:
                j -= 1
            b[i] = j
            j -= 1
        ans = 0
        for i in range(1, n):
            ans = max(ans, b[i] - f[i - 1])
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 9 行：`for i in range(n):` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 6 行 `return 0`；第 24 行 `return ans` |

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
    A["读题：工位的最大间隔"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

