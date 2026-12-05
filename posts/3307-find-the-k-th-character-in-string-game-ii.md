---
title: "3307. 找出第 K 个字符 II"
problem_id: "3307"
slug: "find-the-k-th-character-in-string-game-ii"
difficulty: "困难"
category: "数学"
tags: ["位运算", "递归", "数学"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-the-k-th-character-in-string-game-ii/"
generated: "2026-12-05"
---

# 3307. 找出第 K 个字符 II

> **难度**：困难　**主题**：位运算 · 递归 · 数学　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-the-k-th-character-in-string-game-ii/)

## 一、题意与约束

Alice 和 Bob 正在玩一个游戏。最初，Alice 有一个字符串 `word = "a"`。

给定一个<strong>正整数</strong> `k` 和一个整数数组 `operations`，其中 `operations[i]` 表示第 `i` 次操作的<strong>类型</strong>。

现在 Bob 将要求 Alice 按顺序执行<strong>所有</strong>操作：

- 如果 `operations[i] == 0`，将 `word` 的一份<strong>副本追加</strong>到它自身。

- 如果 `operations[i] == 1`，将 `word` 中的每个字符<strong>更改</strong>为英文字母表中的<strong>下一个</strong>字符来生成一个新字符串，并将其<strong>追加</strong>到原始的 `word`。例如，对 `"c"` 进行操作生成 `"cd"`，对 `"zb"` 进行操作生成 `"zbac"`。

在执行所有操作后，返回 `word` 中第 `k` 个字符的值。

<strong>注意</strong>，在第二种类型的操作中，字符 `'z'` 可以变成 `'a'`。

<strong>示例 1:</strong>

<strong>输入：</strong>k = 5, operations = [0,0,0]

<strong>输出：</strong>"a"

<strong>解释：</strong>

最初，`word == "a"`。Alice 按以下方式执行三次操作：

- 将 `"a"` 附加到 `"a"`，`word` 变为 `"aa"`。

- 将 `"aa"` 附加到 `"aa"`，`word` 变为 `"aaaa"`。

- 将 `"aaaa"` 附加到 `"aaaa"`，`word` 变为 `"aaaaaaaa"`。

<strong>示例 2:</strong>

<strong>输入：</strong>k = 10, operations = [0,1,0,1]

<strong>输出：</strong>"b"

<strong>解释：</strong>

最初，`word == "a"`。Alice 按以下方式执行四次操作：

- 将 `"a"` 附加到 `"a"`，`word` 变为 `"aa"`。

- 将 `"bb"` 附加到 `"aa"`，`word` 变为 `"aabb"`。

- 将 `"aabb"` 附加到 `"aabb"`，`word` 变为 `"aabbaabb"`。

- 将 `"bbccbbcc"` 附加到 `"aabbaabb"`，`word` 变为 `"aabbaabbbbccbbcc"`。

<strong>提示：</strong>

- `1 <= k <= 10¹⁴`

- `1 <= operations.length <= 100`

- `operations[i]` 可以是 0 或 1。

- 输入保证在执行所有操作后，`word` 至少有 `k` 个字符。

## 二、思考过程

先抓住题目的对象与目标：**找出第 K 个字符 II**。它被标记为「位运算、递归、数学」，难度为「困难」。

第一层思考：先寻找不变量与封闭形式：模运算、最大公约数、组合计数或奇偶性往往能把模拟降为公式。计算时注意溢出、取模与边界。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **数学**。形式化建模如下：

若运算在模 $m$ 下进行，则利用同余关系
$$a\equiv b\pmod m\ \Rightarrow\ f(a)\equiv f(b)\pmod m.$$
快速幂把 $a^n$ 拆成二进制乘积，递归式 $a^n=(a^{n/2})^2$（偶）或 $a(a^{(n-1)/2})^2$（奇），深度 $O(\log n)$。

![数学结构示意图](../assets/diagrams/math.svg)

*图：公式化：同余、最大公约数与快速幂。*

## 四、算法设计

1. 化为公式或同余式
2. 预处理必要数表
3. 按公式计算
4. 处理溢出与边界

## 五、代码实现

```python3
class Solution:
    def kthCharacter(self, k: int, operations: List[int]) -> str:
        shifts = 0
        for i in range(len(operations) - 1, -1, -1):
            half = 1 << i
            if k > half:
                k -= half
                if operations[i] == 1:
                    shifts += 1
        return chr(ord('a') + shifts % 26)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 4 行：`for i in range(len(operations) - 1, -1, -1):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 10 行 `return chr(ord('a') + shifts % 26)` |

代码的骨架是“维护 数学 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

按定义展开或对指数/规模归纳；模运算保持同余，快速幂每轮规模减半，故结果与复杂度均成立。

## 八、复杂度分析

- **时间**：O(log n)（快速幂/欧几里得）或 O(n)（线性筛/组合递推）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 整数溢出
- 负数取模
- 0 与 1 的边界

## 十、算法地图

```mermaid
flowchart LR
    A["读题：找出第 K 个字符 II"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

