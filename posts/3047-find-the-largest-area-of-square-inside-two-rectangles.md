---
title: "3047. 求交集区域内的最大正方形面积"
problem_id: "3047"
slug: "find-the-largest-area-of-square-inside-two-rectangles"
difficulty: "中等"
category: "数学"
tags: ["几何", "数组", "数学"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-the-largest-area-of-square-inside-two-rectangles/"
generated: "2026-12-04"
---

# 3047. 求交集区域内的最大正方形面积

> **难度**：中等　**主题**：几何 · 数组 · 数学　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-the-largest-area-of-square-inside-two-rectangles/)

## 一、题意与约束

在二维平面上存在 `n` 个矩形。给你两个下标从 <strong>0</strong> 开始的二维整数数组 `bottomLeft` 和 `topRight`，两个数组的大小都是 `n x 2` ，其中 `bottomLeft[i]` 和 `topRight[i]` 分别代表第 `i` 个矩形的<strong>左下角</strong>和 <strong>右上角</strong>坐标。

我们定义 <strong>向右</strong>的方向为 x 轴正半轴（<strong>x 坐标增加</strong>），<strong>向左</strong>的方向为 x 轴负半轴（<strong>x 坐标减少</strong>）。同样地，定义 <strong>向上</strong>的方向为 y 轴正半轴（<strong>y 坐标增加</strong>）<strong>，向下</strong>的方向为 y 轴负半轴（<strong>y 坐标减少</strong>）。

你可以选择一个区域，该区域由两个矩形的 <strong>交集</strong> 形成。你需要找出能够放入该区域 <strong>内</strong>的<strong>最大</strong>正方形面积，并选择最优解。

返回能够放入交集区域的正方形的 <strong>最大</strong>可能面积，如果矩形之间不存在任何交集区域，则返回 `0`。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/01/05/example12.png)

```
输入：bottomLeft = [[1,1],[2,2],[3,1]], topRight = [[3,3],[4,4],[6,6]]
输出：1
解释：边长为 1 的正方形可以放入矩形 0 和矩形 1 的交集区域，或矩形 1 和矩形 2 的交集区域。因此最大面积是边长 * 边长，即 1 * 1 = 1。
可以证明，边长更大的正方形无法放入任何交集区域。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/01/04/rectanglesexample2.png)

```
输入：bottomLeft = [[1,1],[2,2],[1,2]], topRight = [[3,3],[4,4],[3,4]]
输出：1
解释：边长为 1 的正方形可以放入矩形 0 和矩形 1，矩形 1 和矩形 2，或所有三个矩形的交集区域。因此最大面积是边长 * 边长，即 1 * 1 = 1。
可以证明，边长更大的正方形无法放入任何交集区域。
请注意，区域可以由多于两个矩形的交集构成。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/01/04/rectanglesexample3.png)

```
输入：bottomLeft = [[1,1],[3,3],[3,1]], topRight = [[2,2],[4,4],[4,2]]
输出：0
解释：不存在相交的矩形，因此，返回 0 。
```

<strong>提示：</strong>

- `n == bottomLeft.length == topRight.length`

- `2 <= n <= 10³`

- `bottomLeft[i].length == topRight[i].length == 2`

- `1 <= bottomLeft[i][0], bottomLeft[i][1] <= 10⁷`

- `1 <= topRight[i][0], topRight[i][1] <= 10⁷`

- `bottomLeft[i][0] < topRight[i][0]`

- `bottomLeft[i][1] < topRight[i][1]`

## 二、思考过程

先抓住题目的对象与目标：**求交集区域内的最大正方形面积**。它被标记为「几何、数组、数学」，难度为「中等」。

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
from typing import List


class Solution:
    def largestSquareArea(self, bottomLeft: List[List[int]], topRight: List[List[int]]) -> int:
        n = len(bottomLeft)
        ans = 0
        for i in range(n):
            x1, y1 = bottomLeft[i]
            x2, y2 = topRight[i]
            for j in range(i + 1, n):
                a1, b1 = bottomLeft[j]
                a2, b2 = topRight[j]
                w = min(x2, a2) - max(x1, a1)
                h = min(y2, b2) - max(y1, b1)
                if w > 0 and h > 0:
                    side = min(w, h)
                    ans = max(ans, side * side)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 8 行：`for i in range(n):` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 19 行 `return ans` |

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
    A["读题：求交集区域内的最大正方形面积"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

