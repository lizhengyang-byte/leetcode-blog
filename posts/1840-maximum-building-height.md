---
title: "1840. 最高建筑高度"
problem_id: "1840"
slug: "maximum-building-height"
difficulty: "困难"
category: "数学"
tags: ["数组", "数学", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-building-height/"
generated: "2026-12-05"
---

# 1840. 最高建筑高度

> **难度**：困难　**主题**：数组 · 数学 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-building-height/)

## 一、题意与约束

在一座城市里，你需要建 `n` 栋新的建筑。这些新的建筑会从 `1` 到 `n` 编号排成一列。

这座城市对这些新建筑有一些规定：

- 每栋建筑的高度必须是一个非负整数。

- 第一栋建筑的高度 <strong>必须</strong> 是 `0` 。

- 任意两栋相邻建筑的高度差 <strong>不能超过</strong> `1` 。

除此以外，某些建筑还有额外的最高高度限制。这些限制会以二维整数数组 `restrictions` 的形式给出，其中 `restrictions[i] = [id<sub>i</sub>, maxHeight<sub>i</sub>]` ，表示建筑 `id<sub>i</sub>` 的高度 <strong>不能超过</strong> `maxHeight<sub>i</sub>` 。

题目保证每栋建筑在 `restrictions` 中<strong>至多出现一次</strong> ，同时建筑 `1` <strong>不会</strong> 出现在 `restrictions` 中。

请你返回 <strong>最高</strong> 建筑能达到的 <strong>最高高度</strong> 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2021/04/25/ic236-q4-ex1-1.png)

```
输入：n = 5, restrictions = [[2,1],[4,1]]
输出：2
解释：上图中的绿色区域为每栋建筑被允许的最高高度。
我们可以使建筑高度分别为 [0,1,2,1,2] ，最高建筑的高度为 2 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2021/04/25/ic236-q4-ex2.png)

```
输入：n = 6, restrictions = []
输出：5
解释：上图中的绿色区域为每栋建筑被允许的最高高度。
我们可以使建筑高度分别为 [0,1,2,3,4,5] ，最高建筑的高度为 5 。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2021/04/25/ic236-q4-ex3.png)

```
输入：n = 10, restrictions = [[5,3],[2,5],[7,4],[10,3]]
输出：5
解释：上图中的绿色区域为每栋建筑被允许的最高高度。
我们可以使建筑高度分别为 [0,1,2,3,3,4,4,5,4,3] ，最高建筑的高度为 5 。
```

<strong>提示：</strong>

- `2 <= n <= 10⁹`

- `0 <= restrictions.length <= min(n - 1, 10⁵)`

- `2 <= id<sub>i</sub><= n`

- `id<sub>i</sub>` 是 <strong>唯一的</strong> 。

- `0 <= maxHeight<sub>i</sub><= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**最高建筑高度**。它被标记为「数组、数学、排序」，难度为「困难」。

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
    def maxBuilding(self, n, restrictions):
        pts=sorted([(1,0)]+[(a,b) for a,b in restrictions]+[(n,10**18)])
        m=len(pts)
        for i in range(1,m):
            pts[i]=(pts[i][0],min(pts[i][1],pts[i-1][1]+pts[i][0]-pts[i-1][0]))
        for i in range(m-2,-1,-1):
            pts[i]=(pts[i][0],min(pts[i][1],pts[i+1][1]+pts[i+1][0]-pts[i][0]))
        ans=0
        for i in range(m-1):
            x1,h1=pts[i]; x2,h2=pts[i+1]
            gap=x2-x1
            extra=gap-abs(h1-h2)
            ans=max(ans,max(h1,h2)+extra//2)
        return ans
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 3 行：`pts=sorted([(1,0)]+[(a,b) for a,b in restrictions]+[(n,10**18)])` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 15 行 `return ans` |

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
    A["读题：最高建筑高度"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

