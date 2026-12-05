---
title: "3980. 变换二进制字符串的最少操作次数"
problem_id: "3980"
slug: "minimum-operations-to-transform-binary-string"
difficulty: "中等"
category: "动态规划"
tags: ["贪心", "字符串", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-operations-to-transform-binary-string/"
generated: "2026-12-05"
---

# 3980. 变换二进制字符串的最少操作次数

> **难度**：中等　**主题**：贪心 · 字符串 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-operations-to-transform-binary-string/)

## 一、题意与约束

给你两个长度同为 `n` 的二进制字符串 `s1` 和 `s2` 。

你可以对 `s1` 以任意顺序执行以下操作 <strong>任意</strong>次：

- 选择一个满足 `s1[i]` 为 `'0'` 的下标 `i` ，并将其更改为 `'1'` 。

- 选择一个满足 `0 <= i < n - 1` 且 `s1[i]` 和 `s1[i + 1]` 均为 `'1'` 的下标 `i` 。将这两个字符都更改为 `'0'` 。

返回使 `s1` <strong>等于</strong> `s2` 所需的 <strong>最小</strong>操作次数。如果无法使 `s1` 等于 `s2` ，则返回 -1 。

<strong>示例 1：</strong>

<strong>输入：</strong> s1 = "11", s2 = "00"

<strong>输出：</strong> 1

<strong>解释：</strong>

在一次操作中将下标 0 和 1 从 `'1'` 更改为 `'0'` ，这样 `"11"` 就变成了 `"00"` 。因此，答案为 1 。

<strong>示例 2：</strong>

<strong>输入：</strong> s1 = "01", s2 = "10"

<strong>输出：</strong> 3

<strong>解释：</strong>

- 将下标 0 从 `'0'` 更改为 `'1'` ，这样 `"01"` 就变成了 `"11"` 。

- 将下标 0 和 1 从 `'1'` 更改为 `'0'` ，这样 `"11"` 就变成了 `"00"` 。

- 将下标 0 从 `'0'` 更改为 `'1'` ，这样 `"00"` 就变成了 `"10"` 。

- 因此，答案为 3 。

<strong>示例 3：</strong>

<strong>输入：</strong> s1 = "1", s2 = "0"

<strong>输出：</strong> -1

<strong>解释：</strong>

第一个操作不能将 `'1'` 更改为 `'0'` ，而第二个操作需要两个相邻的字符。因此，这是不可能的。

<strong>提示：</strong>

- `1 <= n == s1.length == s2.length <= 10⁵`

- `s1` 和 `s2` 仅由 `'0'` 和 `'1'` 组成。

## 二、思考过程

先抓住题目的对象与目标：**变换二进制字符串的最少操作次数**。它被标记为「贪心、字符串、动态规划」，难度为「中等」。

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

class Solution:
    def minOperations(self, s1: str, s2: str) -> int:
        n = len(s1)
        INF = float('inf')
        A, B = 0, INF  # A: i-1 定稿；B: i-1 持 1 待与 i 配对（其收尾复原代价已预付）
        for i in range(n):
            a = s1[i] == '1'
            t = s2[i] == '1'
            c1 = 0 if a else 1          # 让 i 当前为 1 的代价
            rest = 1 if t else 0        # i 被消灭后恢复为 1 的代价
            prev_rest = 1 if (i > 0 and s2[i - 1] == '1') else 0
            nA, nB = INF, INF
            if A < INF:
                if (a and t) or ((not a) and (not t)):
                    nA = min(nA, A)
                elif (not a) and t:
                    nA = min(nA, A + 1)
                nB = min(nB, A + c1 + rest)
                if i > 0:
                    # 把 i-1 重新建成 1 再与 i 配对消灭
                    base = A + 1 + prev_rest
                    nA = min(nA, base + c1 + 1 + rest)
                    nB = min(nB, base + c1 + 1 + 1 + rest)
            if B < INF:
                nA = min(nA, B + c1 + 1 + rest)
                nB = min(nB, B + c1 + 1 + 1 + rest)
            A, B = nA, nB
        return -1 if A >= INF else A

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 7 行：`for i in range(n):` |
| 分支 | 9 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 29 行 `return -1 if A >= INF else A` |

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
    A["读题：变换二进制字符串的最少操作次数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

