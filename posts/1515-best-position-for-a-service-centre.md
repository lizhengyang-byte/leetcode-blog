---
title: "1515. 服务中心的最佳位置"
problem_id: "1515"
slug: "best-position-for-a-service-centre"
difficulty: "困难"
category: "数学"
tags: ["几何", "数组", "数学", "随机化"]
language: "Python 3"
source: "https://leetcode.cn/problems/best-position-for-a-service-centre/"
generated: "2026-12-05"
---

# 1515. 服务中心的最佳位置

> **难度**：困难　**主题**：几何 · 数组 · 数学 · 随机化　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/best-position-for-a-service-centre/)

## 一、题意与约束

一家快递公司希望在新城市建立新的服务中心。公司统计了该城市所有客户在二维地图上的坐标，并希望能够以此为依据为新的服务中心选址：使服务中心 <strong>到所有客户的欧几里得距离的总和最小</strong> 。

给你一个数组 `positions` ，其中 `positions[i] = [x<sub>i</sub>, y<sub>i</sub>]` 表示第 `i` 个客户在二维地图上的位置，返回到所有客户的 <strong>欧几里得距离的最小总和 。</strong>

换句话说，请你为服务中心选址，该位置的坐标 `[x<sub>centre</sub>, y<sub>centre</sub>]` 需要使下面的公式取到最小值：

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/07/12/q4_edited.jpg)

与真实值误差在 `10⁻⁵`之内的答案将被视作正确答案。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/07/12/q4_e1.jpg)

```
输入：positions = [[0,1],[1,0],[1,2],[2,1]]
输出：4.00000
解释：如图所示，你可以选 [xcentre, ycentre] = [1, 1] 作为新中心的位置，这样一来到每个客户的距离就都是 1，所有距离之和为 4 ，这也是可以找到的最小值。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/07/12/q4_e3.jpg)

```
输入：positions = [[1,1],[3,3]]
输出：2.82843
解释：欧几里得距离可能的最小总和为 sqrt(2) + sqrt(2) = 2.82843
```

<strong>提示：</strong>

- `1 <= positions.length <= 50`

- `positions[i].length == 2`

- `0 <= x<sub>i</sub>, y<sub>i</sub><= 100`

## 二、思考过程

先抓住题目的对象与目标：**服务中心的最佳位置**。它被标记为「几何、数组、数学、随机化」，难度为「困难」。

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
    def getMinDistSum(self, positions):
        def dist(x, y):
            return sum(((x - px) ** 2 + (y - py) ** 2) ** 0.5 for px, py in positions)
        x = sum(p[0] for p in positions) / len(positions)
        y = sum(p[1] for p in positions) / len(positions)
        best = dist(x, y)
        step = 100.0
        while step > 1e-7:
            improved = False
            for dx, dy in ((step, 0), (-step, 0), (0, step), (0, -step), (step, step), (step, -step), (-step, step), (-step, -step)):
                nx, ny = x + dx, y + dy
                d = dist(nx, ny)
                if d < best:
                    best = d
                    x, y = nx, ny
                    improved = True
                    break
            if not improved:
                step /= 2
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 4 行：`return sum(((x - px) ** 2 + (y - py) ** 2) ** 0.5 for px, py in positions)` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 4 行 `return sum(((x - px) ** 2 + (y - py) ** 2) ** 0.5 for px, py in `；第 21 行 `return best` |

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
    A["读题：服务中心的最佳位置"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

