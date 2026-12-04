---
title: "2438. 二的幂数组中查询范围内的乘积"
problem_id: "2438"
slug: "range-product-queries-of-powers"
difficulty: "中等"
category: "数学"
tags: ["位运算", "数组", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/range-product-queries-of-powers/"
generated: "2026-12-04"
---

# 2438. 二的幂数组中查询范围内的乘积

> **难度**：中等　**主题**：位运算 · 数组 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/range-product-queries-of-powers/)

## 一、题意与约束

给你一个正整数 `n` ，你需要找到一个下标从 <strong>0</strong> 开始的数组 `powers` ，它包含 <strong>最少</strong> 数目的 `2` 的幂，且它们的和为 `n` 。`powers` 数组是 <strong>非递减</strong> 顺序的。根据前面描述，构造 `powers` 数组的方法是唯一的。

同时给你一个下标从 <strong>0</strong> 开始的二维整数数组 `queries` ，其中 `queries[i] = [left<sub>i</sub>, right<sub>i</sub>]` ，其中 `queries[i]` 表示请你求出满足 `left<sub>i</sub><= j <= right<sub>i</sub>` 的所有 `powers[j]` 的乘积。

请你返回一个数组<em></em>`answers` ，长度与<em></em>`queries` 的长度相同，其中<em></em>`answers[i]`是第<em></em>`i` 个查询的答案。由于查询的结果可能非常大，请你将每个 `answers[i]` 都对 `10⁹+ 7` <strong>取余</strong> 。

<strong>示例 1：</strong>

```
输入：n = 15, queries = [[0,1],[2,2],[0,3]]
输出：[2,4,64]
解释：
对于 n = 15 ，得到 powers = [1,2,4,8] 。没法得到元素数目更少的数组。
第 1 个查询的答案：powers[0] * powers[1] = 1 * 2 = 2 。
第 2 个查询的答案：powers[2] = 4 。
第 3 个查询的答案：powers[0] * powers[1] * powers[2] * powers[3] = 1 * 2 * 4 * 8 = 64 。
每个答案对 109 + 7 取余得到的结果都相同，所以返回 [2,4,64] 。
```

<strong>示例 2：</strong>

```
输入：n = 2, queries = [[0,0]]
输出：[2]
解释：
对于 n = 2, powers = [2] 。
唯一一个查询的答案是 powers[0] = 2 。答案对 109 + 7 取余后结果相同，所以返回 [2] 。
```

<strong>提示：</strong>

- `1 <= n <= 10⁹`

- `1 <= queries.length <= 10⁵`

- `0 <= start<sub>i</sub><= end<sub>i</sub>< powers.length`

## 二、思考过程

先抓住题目的对象与目标：**二的幂数组中查询范围内的乘积**。它被标记为「位运算、数组、前缀和」，难度为「中等」。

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
    def productQueries(self, n: int, queries):
        powers = []
        b = 0
        m = n
        while m:
            if m & 1:
                powers.append(1 << b)
            m >>= 1
            b += 1
        MOD = 10**9 + 7
        pref = [1]
        for p in powers:
            pref.append(pref[-1] * p % MOD)
        ans = []
        for l, r in queries:
            ans.append(pref[r + 1] * pow(pref[l], MOD - 2, MOD) % MOD)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 6 行：`while m:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 18 行 `return ans` |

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
    A["读题：二的幂数组中查询范围内的乘积"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

