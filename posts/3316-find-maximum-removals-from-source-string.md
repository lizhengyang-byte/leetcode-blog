---
title: "3316. 从原字符串里进行删除操作的最多次数"
problem_id: "3316"
slug: "find-maximum-removals-from-source-string"
difficulty: "中等"
category: "动态规划"
tags: ["数组", "哈希表", "双指针", "字符串", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-maximum-removals-from-source-string/"
generated: "2026-12-05"
---

# 3316. 从原字符串里进行删除操作的最多次数

> **难度**：中等　**主题**：数组 · 哈希表 · 双指针 · 字符串 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-maximum-removals-from-source-string/)

## 一、题意与约束

给你一个长度为 `n` 的字符串 `source` ，一个字符串 `pattern` 且它是 `source` 的 子序列 ，和一个 <strong>有序</strong> 整数数组 `targetIndices` ，整数数组中的元素是 `[0, n - 1]` 中 <strong>互不相同</strong> 的数字。

定义一次 <strong>操作</strong> 为删除 `source` 中下标在 `idx` 的一个字符，且需要满足：

- `idx` 是 `targetIndices` 中的一个元素。

- 删除字符后，`pattern` 仍然是 `source` 的一个 子序列 。

执行操作后 <strong>不会</strong> 改变字符在 `source` 中的下标位置。比方说，如果从 `"acb"` 中删除 `'c'` ，下标为 2 的字符仍然是 `'b'` 。

请你返回 <strong>最多</strong> 可以进行多少次删除操作。

子序列指的是在原字符串里删除若干个（也可以不删除）字符后，不改变顺序地连接剩余字符得到的字符串。

<strong>示例 1：</strong>

<strong>输入：</strong>source = "abbaa", pattern = "aba", targetIndices = [0,1,2]

<strong>输出：</strong>1

<strong>解释：</strong>

不能删除 `source[0]` ，但我们可以执行以下两个操作之一：

- 删除 `source[1]` ，`source` 变为 `"a_baa"` 。

- 删除 `source[2]` ，`source` 变为 `"ab_aa"` 。

<strong>示例 2：</strong>

<strong>输入：</strong>source = "bcda", pattern = "d", targetIndices = [0,3]

<strong>输出：</strong>2

<strong>解释：</strong>

进行两次操作，删除 `source[0]` 和 `source[3]` 。

<strong>示例 3：</strong>

<strong>输入：</strong>source = "dda", pattern = "dda", targetIndices = [0,1,2]

<strong>输出：</strong>0

<strong>解释：</strong>

不能在 `source` 中删除任何字符。

<strong>示例 4：</strong>

<strong>输入：</strong>source = "yeyeykyded", pattern = "yeyyd", targetIndices = [0,2,3,4]

<strong>输出：</strong>2

<strong>解释：</strong>

进行两次操作，删除 `source[2]` 和 `source[3]` 。

<strong>提示：</strong>

- `1 <= n == source.length <= 3 * 10³`

- `1 <= pattern.length <= n`

- `1 <= targetIndices.length <= n`

- `targetIndices` 是一个升序数组。

- 输入保证 `targetIndices` 包含的元素在 `[0, n - 1]` 中且互不相同。

- `source` 和 `pattern` 只包含小写英文字母。

- 输入保证 `pattern` 是 `source` 的一个子序列。

## 二、思考过程

先抓住题目的对象与目标：**从原字符串里进行删除操作的最多次数**。它被标记为「数组、哈希表、双指针、字符串」，难度为「中等」。

第一层思考：把“求一个最优值/方案数”转成“求一组状态的值”。先确定最后一步从哪里来，再倒推状态转移；用表格保存重叠子问题的答案，避免重复搜索。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **动态规划**。形式化建模如下：

设状态集合为 $S$，$dp[s]$ 表示到达状态 $s$ 的最优值或方案数。转移写作
$$dp[s]=\operatorname*{opt}_{t\in \operatorname{pre}(s)}\lbrace dp[t]\oplus w(t,s)\rbrace,$$
其中 $\operatorname{pre}(s)$ 是前驱集合，$\oplus$ 依题意取加、取最小或计数相加。初始状态满足 $dp[s_0]=base$，最终答案是目标状态的值。

![动态规划结构示意图](../assets/diagrams/dp.svg)

*图：状态依赖图：先算前驱，再算当前状态。*

## 四、算法设计

1. 定义状态与答案的对应关系
2. 写出转移方程和初值
3. 按依赖顺序递推
4. 从目标状态取答案

## 五、代码实现

```python3
from typing import List

class Solution:
    def maxRemovals(self, source: str, pattern: str, targetIndices: List[int]) -> int:
        n, m = len(source), len(pattern)
        tset = set(targetIndices)
        INF = 10 ** 9
        prev = [INF] * (m + 1)
        prev[0] = 0
        for i in range(n):
            cur = [INF] * (m + 1)
            for j in range(m + 1):
                if prev[j] == INF:
                    continue
                if prev[j] < cur[j]:
                    cur[j] = prev[j]
                if j < m and source[i] == pattern[j]:
                    c = prev[j] + (1 if i in tset else 0)
                    if c < cur[j + 1]:
                        cur[j + 1] = c
            prev = cur
        return len(targetIndices) - prev[m]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 10 行：`for i in range(n):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 22 行 `return len(targetIndices) - prev[m]` |

代码的骨架是“维护 动态规划 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

归纳假设：所有前驱状态的最优值已正确。转移枚举了到达当前状态的最后一步，故不漏解；取最优或计数相加保持最优性/计数完备性。

## 八、复杂度分析

- **时间**：O(状态数 × 单状态转移数)，常见为 O(n)、O(n²) 或 O(n·W)
- **空间**：O(状态数)，可用滚动数组压缩

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 初始化是否覆盖空状态/长度为 1 的状态
- 转移顺序是否保证前驱先算
- 答案取最大值还是计数相加

## 十、算法地图

```mermaid
flowchart LR
    A["读题：从原字符串里进行删除操作的最多次数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

