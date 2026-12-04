---
title: "2280. 表示一个折线图的最少线段数"
problem_id: "2280"
slug: "minimum-lines-to-represent-a-line-chart"
difficulty: "中等"
category: "数学"
tags: ["几何", "数组", "数学", "数论", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-lines-to-represent-a-line-chart/"
generated: "2026-12-04"
---

# 2280. 表示一个折线图的最少线段数

> **难度**：中等　**主题**：几何 · 数组 · 数学 · 数论 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-lines-to-represent-a-line-chart/)

## 一、题意与约束

给你一个二维整数数组 `stockPrices` ，其中 `stockPrices[i] = [day<sub>i</sub>, price<sub>i</sub>]` 表示股票在 `day<sub>i</sub>` 的价格为 `price<sub>i</sub>` 。<strong>折线图</strong> 是一个二维平面上的若干个点组成的图，横坐标表示日期，纵坐标表示价格，折线图由相邻的点连接而成。比方说下图是一个例子：

![题面示意图](https://assets.leetcode.com/uploads/2022/03/30/1920px-pushkin_population_historysvg.png)

请你返回要表示一个折线图所需要的 <strong>最少线段数</strong> 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/03/30/ex0.png)

```
输入：stockPrices = [[1,7],[2,6],[3,5],[4,4],[5,4],[6,3],[7,2],[8,1]]
输出：3
解释：
上图为输入对应的图，横坐标表示日期，纵坐标表示价格。
以下 3 个线段可以表示折线图：
- 线段 1 （红色）从 (1,7) 到 (4,4) ，经过 (1,7) ，(2,6) ，(3,5) 和 (4,4) 。
- 线段 2 （蓝色）从 (4,4) 到 (5,4) 。
- 线段 3 （绿色）从 (5,4) 到 (8,1) ，经过 (5,4) ，(6,3) ，(7,2) 和 (8,1) 。
可以证明，无法用少于 3 条线段表示这个折线图。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/03/30/ex1.png)

```
输入：stockPrices = [[3,4],[1,2],[7,8],[2,3]]
输出：1
解释：
如上图所示，折线图可以用一条线段表示。
```

<strong>提示：</strong>

- `1 <= stockPrices.length <= 10⁵`

- `stockPrices[i].length == 2`

- `1 <= day<sub>i</sub>, price<sub>i</sub><= 10⁹`

- 所有 `day<sub>i</sub>` <strong>互不相同</strong> 。

## 二、思考过程

先抓住题目的对象与目标：**表示一个折线图的最少线段数**。它被标记为「几何、数组、数学、数论」，难度为「中等」。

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
    def minimumLines(self, stockPrices):
        if len(stockPrices) <= 1:
            return 0
        pts = sorted(stockPrices)
        ans = 1
        for i in range(2, len(pts)):
            (x0, y0), (x1, y1), (x2, y2) = pts[i - 2], pts[i - 1], pts[i]
            if (y1 - y0) * (x2 - x1) != (y2 - y1) * (x1 - x0):
                ans += 1
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 7 行：`for i in range(2, len(pts)):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 4 行 `return 0`；第 11 行 `return ans` |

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
    A["读题：表示一个折线图的最少线段数"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

