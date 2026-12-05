---
title: "1828. 统计一个圆中点的数目"
problem_id: "1828"
slug: "queries-on-number-of-points-inside-a-circle"
difficulty: "中等"
category: "数学"
tags: ["几何", "数组", "数学"]
language: "Python 3"
source: "https://leetcode.cn/problems/queries-on-number-of-points-inside-a-circle/"
generated: "2026-12-05"
---

# 1828. 统计一个圆中点的数目

> **难度**：中等　**主题**：几何 · 数组 · 数学　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/queries-on-number-of-points-inside-a-circle/)

## 一、题意与约束

给你一个数组 `points` ，其中 `points[i] = [x<sub>i</sub>, y<sub>i</sub>]` ，表示第 `i` 个点在二维平面上的坐标。多个点可能会有 <strong>相同</strong> 的坐标。

同时给你一个数组 `queries` ，其中 `queries[j] = [x<sub>j</sub>, y<sub>j</sub>, r<sub>j</sub>]` ，表示一个圆心在 `(x<sub>j</sub>, y<sub>j</sub>)` 且半径为 `r<sub>j</sub>`<sub></sub>的圆。

对于每一个查询 `queries[j]` ，计算在第 `j` 个圆 <strong>内</strong> 点的数目。如果一个点在圆的 <strong>边界上</strong> ，我们同样认为它在圆 <strong>内</strong> 。

请你返回一个数组<em></em>`answer` ，其中<em></em>`answer[j]`是第 `j` 个查询的答案。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/03/25/chrome_2021-03-25_22-34-16.png)

```
输入：points = [[1,3],[3,3],[5,3],[2,2]], queries = [[2,3,1],[4,3,1],[1,1,2]]
输出：[3,2,2]
解释：所有的点和圆如上图所示。
queries[0] 是绿色的圆，queries[1] 是红色的圆，queries[2] 是蓝色的圆。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/03/25/chrome_2021-03-25_22-42-07.png)

```
输入：points = [[1,1],[2,2],[3,3],[4,4],[5,5]], queries = [[1,2,2],[2,2,2],[4,3,2],[4,3,3]]
输出：[2,3,2,4]
解释：所有的点和圆如上图所示。
queries[0] 是绿色的圆，queries[1] 是红色的圆，queries[2] 是蓝色的圆，queries[3] 是紫色的圆。
```

<strong>提示：</strong>

- `1 <= points.length <= 500`

- `points[i].length == 2`

- `0 <= x<sub>​​​​​​i</sub>, y<sub>​​​​​​i</sub><= 500`

- `1 <= queries.length <= 500`

- `queries[j].length == 3`

- `0 <= x<sub>j</sub>, y<sub>j</sub><= 500`

- `1 <= r<sub>j</sub><= 500`

- 所有的坐标都是整数。

## 二、思考过程

先抓住题目的对象与目标：**统计一个圆中点的数目**。它被标记为「几何、数组、数学」，难度为「中等」。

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
    def countPoints(self, points, queries):
        res = []
        for x, y, r in queries:
            r2 = r * r
            cnt = 0
            for px, py in points:
                dx = px - x
                dy = py - y
                if dx * dx + dy * dy <= r2:
                    cnt += 1
            res.append(cnt)
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 4 行：`for x, y, r in queries:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 13 行 `return res` |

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
    A["读题：统计一个圆中点的数目"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

