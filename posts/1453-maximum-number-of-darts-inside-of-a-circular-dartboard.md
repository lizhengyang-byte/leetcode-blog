---
title: "1453. 圆形靶内的最大飞镖数量"
problem_id: "1453"
slug: "maximum-number-of-darts-inside-of-a-circular-dartboard"
difficulty: "困难"
category: "数学"
tags: ["几何", "数组", "数学"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-number-of-darts-inside-of-a-circular-dartboard/"
generated: "2026-12-05"
---

# 1453. 圆形靶内的最大飞镖数量

> **难度**：困难　**主题**：几何 · 数组 · 数学　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-number-of-darts-inside-of-a-circular-dartboard/)

## 一、题意与约束

Alice 向一面非常大的墙上掷出 `n` 支飞镖。给你一个数组 `darts` ，其中 `darts[i] = [x<sub>i</sub>, y<sub>i</sub>]` 表示 Alice 掷出的第 `i` 支飞镖落在墙上的位置。

Bob 知道墙上所有 `n` 支飞镖的位置。他想要往墙上放置一个半径为 `r` 的圆形靶。使 Alice 掷出的飞镖尽可能多地落在靶上。

给你整数 `r` ，请返回能够落在 <strong>任意</strong> 半径为 `r` 的圆形靶内或靶上的最大飞镖数。

<strong>示例 1 ：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2020/04/29/sample_1_1806.png)

```
输入：darts = [[-2,0],[2,0],[0,2],[0,-2]], r = 2
输出：4
解释：如果圆形靶的圆心为 (0,0) ，半径为 2 ，所有的飞镖都落在靶上，此时落在靶上的飞镖数最大，值为 4 。
```

<strong>示例 2 ：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2020/04/29/sample_2_1806.png)

```
输入：darts = [[-3,0],[3,0],[2,6],[5,4],[0,9],[7,8]], r = 5
输出：5
解释：如果圆形靶的圆心为 (0,4) ，半径为 5 ，则除了 (7,8) 之外的飞镖都落在靶上，此时落在靶上的飞镖数最大，值为 5 。
```

<strong>提示：</strong>

- `1 <= darts.length <= 100`

- `darts[i].length == 2`

- `-10⁴<= x<sub>i</sub>, y<sub>i</sub><= 10⁴`

- `darts` 中的元素互不相同

- `1 <= r <= 5000`

## 二、思考过程

先抓住题目的对象与目标：**圆形靶内的最大飞镖数量**。它被标记为「几何、数组、数学」，难度为「困难」。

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
    def numPoints(self, darts, r):
        import math
        n = len(darts)
        best = 1
        for i in range(n):
            for j in range(i + 1, n):
                x1, y1 = darts[i]
                x2, y2 = darts[j]
                dx = x2 - x1
                dy = y2 - y1
                dist = math.hypot(dx, dy)
                if dist > 2 * r + 1e-9 or dist == 0:
                    continue
                mx = (x1 + x2) / 2
                my = (y1 + y2) / 2
                h = math.sqrt(max(0.0, r * r - (dist / 2) ** 2))
                ux = -dy / dist
                uy = dx / dist
                for sign in (1, -1):
                    cx = mx + sign * h * ux
                    cy = my + sign * h * uy
                    cnt = sum(1 for x, y in darts if math.hypot(x - cx, y - cy) <= r + 1e-9)
                    best = max(best, cnt)
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 6 行：`for i in range(n):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 25 行 `return best` |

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
    A["读题：圆形靶内的最大飞镖数量"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

