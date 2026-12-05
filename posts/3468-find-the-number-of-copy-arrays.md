---
title: "3468. 可行数组的数目"
problem_id: "3468"
slug: "find-the-number-of-copy-arrays"
difficulty: "中等"
category: "数学"
tags: ["数组", "数学"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-the-number-of-copy-arrays/"
generated: "2026-12-05"
---

# 3468. 可行数组的数目

> **难度**：中等　**主题**：数组 · 数学　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-the-number-of-copy-arrays/)

## 一、题意与约束

给你一个长度为 `n` 的数组 `original` 和一个长度为 `n x 2` 的二维数组 `bounds`，其中 `bounds[i] = [u<sub>i</sub>, v<sub>i</sub>]`。

你需要找到长度为 `n` 且满足以下条件的 <strong>可能的</strong>数组 `copy` 的数量：

- 对于 `1 <= i <= n - 1` ，都有 `(copy[i] - copy[i - 1]) == (original[i] - original[i - 1])` 。

- 对于 `0 <= i <= n - 1` ，都有 `u<sub>i</sub><= copy[i] <= v<sub>i</sub>`<sub></sub>。

返回满足这些条件的数组数目。

<strong>示例 1</strong>

<strong>输入：</strong>original = [1,2,3,4], bounds = [[1,2],[2,3],[3,4],[4,5]]

<strong>输出：</strong>2

<strong>解释：</strong>

可能的数组为：

- `[1, 2, 3, 4]`

- `[2, 3, 4, 5]`

<strong>示例 2</strong>

<strong>输入：</strong>original = [1,2,3,4], bounds = [[1,10],[2,9],[3,8],[4,7]]

<strong>输出：</strong>4

<strong>解释：</strong>

可能的数组为：

- `[1, 2, 3, 4]`

- `[2, 3, 4, 5]`

- `[3, 4, 5, 6]`

- `[4, 5, 6, 7]`

<strong>示例 3</strong>

<strong>输入：</strong>original = [1,2,1,2], bounds = [[1,1],[2,3],[3,3],[2,3]]

<strong>输出：</strong>0

<strong>解释：</strong>

没有可行的数组。

<strong>提示：</strong>

- `2 <= n == original.length <= 10⁵`

- `1 <= original[i] <= 10⁹`

- `bounds.length == n`

- `bounds[i].length == 2`

- `1 <= bounds[i][0] <= bounds[i][1] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**可行数组的数目**。它被标记为「数组、数学」，难度为「中等」。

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
    def countArrays(self, original: List[int], bounds: List[List[int]]) -> int:
        o0 = original[0]
        lo = -10**30
        hi = 10**30
        for i in range(len(original)):
            off = original[i] - o0
            lo = max(lo, bounds[i][0] - off)
            hi = min(hi, bounds[i][1] - off)
        return max(0, hi - lo + 1)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 6 行：`for i in range(len(original)):` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 10 行 `return max(0, hi - lo + 1)` |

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
    A["读题：可行数组的数目"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

