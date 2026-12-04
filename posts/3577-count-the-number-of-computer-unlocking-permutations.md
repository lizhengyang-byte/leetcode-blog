---
title: "3577. 统计计算机解锁顺序排列数"
problem_id: "3577"
slug: "count-the-number-of-computer-unlocking-permutations"
difficulty: "中等"
category: "数学"
tags: ["脑筋急转弯", "数组", "数学", "组合数学"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-the-number-of-computer-unlocking-permutations/"
generated: "2026-12-04"
---

# 3577. 统计计算机解锁顺序排列数

> **难度**：中等　**主题**：脑筋急转弯 · 数组 · 数学 · 组合数学　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-the-number-of-computer-unlocking-permutations/)

## 一、题意与约束

给你一个长度为 `n` 的数组 `complexity`。

在房间里有 `n` 台 <strong>上锁的</strong>计算机，这些计算机的编号为 0 到 `n - 1`，每台计算机都有一个 <strong>唯一</strong>的密码。编号为 `i` 的计算机的密码复杂度为 `complexity[i]`。

编号为 0 的计算机密码已经 <strong>解锁</strong>，并作为根节点。其他所有计算机必须通过它或其他已经解锁的计算机来解锁，具体规则如下：

- 可以使用编号为 `j` 的计算机的密码解锁编号为 `i` 的计算机，其中 `j` 是任何小于 `i` 的整数，且满足 `complexity[j] < complexity[i]`（即 `j < i` 并且 `complexity[j] < complexity[i]`）。

- 要解锁编号为 `i` 的计算机，你需要事先解锁一个编号为 `j` 的计算机，满足 `j < i` 并且 `complexity[j] < complexity[i]`。

求共有多少种 `[0, 1, 2, ..., (n - 1)]` 的排列方式，能够表示从编号为 0 的计算机（唯一初始解锁的计算机）开始解锁所有计算机的有效顺序。

由于答案可能很大，返回结果需要对 <strong>10⁹+ 7</strong> 取余数。

<strong>注意：</strong>编号为 0 的计算机的密码已解锁，而 <strong>不是</strong>排列中第一个位置的计算机密码已解锁。

<strong>排列</strong>是一个数组中所有元素的重新排列。

<strong>示例 1：</strong>

<strong>输入：</strong> complexity = [1,2,3]

<strong>输出：</strong> 2

<strong>解释：</strong>

有效的排列有：

- [0, 1, 2]

- 首先使用根密码解锁计算机 0。

- 使用计算机 0 的密码解锁计算机 1，因为 `complexity[0] < complexity[1]`。

- 使用计算机 1 的密码解锁计算机 2，因为 `complexity[1] < complexity[2]`。

- [0, 2, 1]

- 首先使用根密码解锁计算机 0。

- 使用计算机 0 的密码解锁计算机 2，因为 `complexity[0] < complexity[2]`。

- 使用计算机 0 的密码解锁计算机 1，因为 `complexity[0] < complexity[1]`。

<strong>示例 2：</strong>

<strong>输入：</strong> complexity = [3,3,3,4,4,4]

<strong>输出：</strong> 0

<strong>解释：</strong>

没有任何排列能够解锁所有计算机。

<strong>提示：</strong>

- `2 <= complexity.length <= 10⁵`

- `1 <= complexity[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**统计计算机解锁顺序排列数**。它被标记为「脑筋急转弯、数组、数学、组合数学」，难度为「中等」。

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
    def countPermutations(self, complexity: List[int]) -> int:
        MOD = 10 ** 9 + 7
        first = complexity[0]
        for v in complexity[1:]:
            if v <= first:
                return 0
        ans = 1
        for i in range(2, len(complexity)):
            ans = ans * i % MOD
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 5 行：`for v in complexity[1:]:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 7 行 `return 0`；第 11 行 `return ans` |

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
    A["读题：统计计算机解锁顺序排列数"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

