---
title: "3003. 执行操作后的最大分割数量"
problem_id: "3003"
slug: "maximize-the-number-of-partitions-after-operations"
difficulty: "困难"
category: "动态规划"
tags: ["位运算", "字符串", "动态规划", "位掩码"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximize-the-number-of-partitions-after-operations/"
generated: "2026-12-05"
---

# 3003. 执行操作后的最大分割数量

> **难度**：困难　**主题**：位运算 · 字符串 · 动态规划 · 位掩码　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximize-the-number-of-partitions-after-operations/)

## 一、题意与约束

给定一个字符串 `s` 和一个整数 `k`。

首先，你最多可以更改 `s` 中的 <strong>一处</strong> 下标对应字符为另一个小写英文字母。

之后，执行以下分割操作，直到 `s` 变为 <strong>空串</strong>：

- 选择 `s` 的最长 <strong>前缀</strong>，该前缀最多包含 `k` 个 <strong>不同</strong>字符。

- 从 `s` 中 <strong>删除</strong>这个前缀，并将分割数量加一。如果有剩余字符，它们在 `s` 中保持原来的顺序。

返回一个整数，表示在 <strong>最多</strong> 改变一处下标对应字符的情况下，经过操作后得到的最大分割数。

<strong>示例 1：</strong>

<strong>输入：</strong>s = "accca", k = 2

<strong>输出：</strong>3

<strong>解释：</strong>

最好的方式是把 `s[2]` 变为除了 a 和 c 之外的东西，比如 b。然后它变成了 `"acbca"`。

然后我们执行以下操作：

- 最多包含 2 个不同字符的最长前缀是 `"ac"`，我们删除它然后 `s` 变为 `"bca"`。

- 现在最多包含 2 个不同字符的最长前缀是 `"bc"`，所以我们删除它然后 `s` 变为 `"a"`。

- 最后，我们删除 `"a"` 并且 `s` 变成空串，所以该过程结束。

进行操作时，字符串被分成 3 个部分，所以答案是 3。

<strong>示例 2：</strong>

<strong>输入：</strong>s = "aabaab", k = 3

<strong>输出：</strong>1

<strong>解释：</strong>

一开始 `s` 包含 2 个不同的字符，所以无论我们改变哪个， 它最多包含 3 个不同字符，因此最多包含 3 个不同字符的最长前缀始终是所有字符，因此答案是 1。

<strong>示例 3：</strong>

<strong>输入：</strong>s = "xxyz", k = 1

<strong>输出：</strong>4

<strong>解释：</strong>

最好的方式是将 `s[0]` 或 `s[1]` 变为 `s` 中字符以外的东西，例如将 `s[0]` 变为 `w`。

然后 `s` 变为 `"wxyz"`，包含 4 个不同的字符，所以当 `k` 为 1，它将分为 4 个部分。

<strong>提示：</strong>

- `1 <= s.length <= 10⁴`

- `s` 只包含小写英文字母。

- `1 <= k <= 26`

## 二、思考过程

先抓住题目的对象与目标：**执行操作后的最大分割数量**。它被标记为「位运算、字符串、动态规划、位掩码」，难度为「困难」。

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
    def maxPartitionsAfterOperations(self, s: str, k: int) -> int:
        if len(set(s))+1<=k:return 1
        d0={0:0};d1={}
        for c in s:
            b=1<<(ord(c)-97)
            n0={};n1={}
            def put(d,m,v):
                if d.get(m,-1)<v:d[m]=v
            for m,v in d0.items():
                if m&b:put(n0,m,v)
                elif m.bit_count()<k:put(n0,m|b,v)
                else:put(n0,b,v+1)
                for j in range(26):
                    x=1<<j
                    if m&x:put(n1,m,v)
                    elif m.bit_count()<k:put(n1,m|x,v)
                    else:put(n1,x,v+1)
            for m,v in d1.items():
                if m&b:put(n1,m,v)
                elif m.bit_count()<k:put(n1,m|b,v)
                else:put(n1,b,v+1)
            d0,d1=n0,n1
        return max(max(d0.values())+1,max(d1.values())+1)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 5 行：`for c in s:` |
| 分支 | 11 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 3 行 `if len(set(s))+1<=k:return 1`；第 24 行 `return max(max(d0.values())+1,max(d1.values())+1)` |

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
    A["读题：执行操作后的最大分割数量"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

