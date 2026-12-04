---
title: "2033. 获取单值网格的最小操作数"
problem_id: "2033"
slug: "minimum-operations-to-make-a-uni-value-grid"
difficulty: "中等"
category: "数学"
tags: ["数组", "数学", "矩阵", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-operations-to-make-a-uni-value-grid/"
generated: "2026-12-04"
---

# 2033. 获取单值网格的最小操作数

> **难度**：中等　**主题**：数组 · 数学 · 矩阵 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-operations-to-make-a-uni-value-grid/)

## 一、题意与约束

给你一个大小为 `m x n` 的二维整数网格 `grid` 和一个整数 `x` 。

每一次操作，你可以对 `grid` 中的任一元素 <strong>加</strong> `x` 或 <strong>减</strong> `x` 。

<strong>单值网格</strong> 是全部元素都相等的网格。

返回使网格化为 <strong>单值</strong> 网格所需的 <strong>最小</strong> 操作数。如果不能，返回 -1 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/09/21/gridtxt.png)

```
输入：grid = [[2,4],[6,8]], x = 2
输出：4
解释：可以执行下述操作使所有元素都等于 4 ： 
- 2 加 x 一次。
- 6 减 x 一次。
- 8 减 x 两次。
共计 4 次操作。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/09/21/gridtxt-1.png)

```
输入：grid = [[1,5],[2,3]], x = 1
输出：5
解释：可以使所有元素都等于 3 。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/09/21/gridtxt-2.png)

```
输入：grid = [[1,2],[3,4]], x = 2
输出：-1
解释：无法使所有元素相等。
```

<strong>提示：</strong>

- `m == grid.length`

- `n == grid[i].length`

- `1 <= m, n <= 10⁵`

- `1 <= m * n <= 10⁵`

- `1 <= x, grid[i][j] <= 10⁴`

## 二、思考过程

先抓住题目的对象与目标：**获取单值网格的最小操作数**。它被标记为「数组、数学、矩阵、排序」，难度为「中等」。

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
    def minOperations(self, grid, x):
        vals=[v for r in grid for v in r]
        vals.sort()
        base=vals[0]
        for v in vals:
            if (v-base)%x: return -1
        med=vals[len(vals)//2]
        return sum(abs(v-med)//x for v in vals)
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 3 行：`vals=[v for r in grid for v in r]` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 7 行 `if (v-base)%x: return -1`；第 9 行 `return sum(abs(v-med)//x for v in vals)` |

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
    A["读题：获取单值网格的最小操作数"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

