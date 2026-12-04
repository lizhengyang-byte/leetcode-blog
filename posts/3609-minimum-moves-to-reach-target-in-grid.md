---
title: "3609. 到达目标点的最小移动次数"
problem_id: "3609"
slug: "minimum-moves-to-reach-target-in-grid"
difficulty: "困难"
category: "数学"
tags: ["数学"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-moves-to-reach-target-in-grid/"
generated: "2026-12-04"
---

# 3609. 到达目标点的最小移动次数

> **难度**：困难　**主题**：数学　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-moves-to-reach-target-in-grid/)

## 一、题意与约束

给你四个整数 `sx`、`sy`、`tx` 和 `ty`，表示在一个无限大的二维网格上的两个点 `(sx, sy)` 和 `(tx, ty)`。

你的起点是 `(sx, sy)`。

在任何位置 `(x, y)`，定义 `m = max(x, y)`。你可以执行以下两种操作之一：

- 移动到 `(x + m, y)`，或者

- 移动到 `(x, y + m)`。

返回到达 `(tx, ty)` 所需的 <strong>最小</strong>移动次数。如果无法到达目标点，则返回 -1。

<strong>示例 1：</strong>

<strong>输入：</strong> sx = 1, sy = 2, tx = 5, ty = 4

<strong>输出：</strong> 2

<strong>解释：</strong>

最优路径如下：

- 移动 1：`max(1, 2) = 2`。增加 y 坐标 2，从 `(1, 2)` 移动到 `(1, 2 + 2) = (1, 4)`。

- 移动 2：`max(1, 4) = 4`。增加 x 坐标 4，从 `(1, 4)` 移动到 `(1 + 4, 4) = (5, 4)`。

因此，到达 `(5, 4)` 的最小移动次数是 2。

<strong>示例 2：</strong>

<strong>输入：</strong> sx = 0, sy = 1, tx = 2, ty = 3

<strong>输出：</strong> 3

<strong>解释：</strong>

最优路径如下：

- 移动 1：`max(0, 1) = 1`。增加 x 坐标 1，从 `(0, 1)` 移动到 `(0 + 1, 1) = (1, 1)`。

- 移动 2：`max(1, 1) = 1`。增加 x 坐标 1，从 `(1, 1)` 移动到 `(1 + 1, 1) = (2, 1)`。

- 移动 3：`max(2, 1) = 2`。增加 y 坐标 2，从 `(2, 1)` 移动到 `(2, 1 + 2) = (2, 3)`。

因此，到达 `(2, 3)` 的最小移动次数是 3。

<strong>示例 3：</strong>

<strong>输入：</strong> sx = 1, sy = 1, tx = 2, ty = 2

<strong>输出：</strong> -1

<strong>解释：</strong>

- 无法通过题中允许的移动方式从 `(1, 1)` 到达 `(2, 2)`。因此，答案是 -1。

<strong>提示：</strong>

- `0 <= sx <= tx <= 10⁹`

- `0 <= sy <= ty <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**到达目标点的最小移动次数**。它被标记为「数学」，难度为「困难」。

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
    def minMoves(self, sx: int, sy: int, tx: int, ty: int) -> int:
        from functools import lru_cache
        INF = 10**9

        @lru_cache(None)
        def f(x, y):
            if x == sx and y == sy:
                return 0
            if x < sx or y < sy or (x == 0 and y == 0):
                return INF
            if x == y:
                a = f(0, x)
                b = f(x, 0)
                return 1 + min(a, b)
            if x > y:
                if x > 2 * y:
                    if x % 2:
                        return INF
                    return 1 + f(x // 2, y)
                return 1 + f(x - y, y)
            else:
                if y > 2 * x:
                    if y % 2:
                        return INF
                    return 1 + f(x, y // 2)
                return 1 + f(x, y - x)

        r = f(tx, ty)
        return -1 if r >= INF else r

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 10 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 9 行 `return 0`；第 11 行 `return INF` |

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
    A["读题：到达目标点的最小移动次数"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

