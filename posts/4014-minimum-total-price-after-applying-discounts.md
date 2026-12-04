---
title: "4014. 应用折扣后的最低总价"
problem_id: "4014"
slug: "minimum-total-price-after-applying-discounts"
difficulty: "中等"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-total-price-after-applying-discounts/"
generated: "2026-12-04"
---

# 4014. 应用折扣后的最低总价

> **难度**：中等　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-total-price-after-applying-discounts/)

## 一、题意与约束

给你两个整数数组 `prices` 和 `discounts`。

`prices[i]` 表示第 `i<sup>th</sup>` 件商品的价格，`discounts[j]` 表示一个折扣百分比。

你可以按照以下规则使用折扣：

- 每个折扣 <strong>最多</strong>只能用于一件商品。

- 每件商品<strong>最多</strong> 只能使用一个折扣。

- 商品也可以不使用任何折扣。

如果将 `d`% 的折扣应用于价格为 `p` 的商品，则其最终价格为 `(p * (100 - d)) / 100`。最终价格<strong>不进行四舍五入</strong>。

请以最优方式分配折扣，并返回所有商品最终价格之和的 <strong>最小值</strong>。与实际答案的误差在 `10⁻⁵` 以内的结果都将被接受。

<strong>示例 1：</strong>

<strong>输入：</strong> prices = [10,30,21], discounts = [50,60]

<strong>输出：</strong> 32.50000

<strong>解释：</strong>

- 将 `discounts[1] = 60` 应用于 `prices[1] = 30`，则最终价格为 `30 * (100 - 60) / 100 = 12`。

- 将 `discounts[0] = 50` 应用于 `prices[2] = 21`，则最终价格为 `21 * (100 - 50) / 100 = 10.5`。

- `prices[0] = 10` 不使用折扣，因此价格仍为 10。

总价为 `12 + 10.5 + 10 = 32.50000`，这是可能得到的最小值。

<strong>示例 2：</strong>

<strong>输入：</strong> prices = [100,70], discounts = [10,40,50]

<strong>输出：</strong> 92.00000

<strong>解释：</strong>

- 将 `discounts[2] = 50` 应用于 `prices[0] = 100`，则最终价格为 `100 * (100 - 50) / 100 = 50`。

- 将 `discounts[1] = 40` 应用于 `prices[1] = 70`，则最终价格为 `70 * (100 - 40) / 100 = 42`。

总价为 `50 + 42 = 92.00000`，这是可能得到的最小值。

<strong>示例 3：</strong>

<strong>输入：</strong> prices = [7,3,9], discounts = [100,100]

<strong>输出：</strong> 3.00000

<strong>解释：</strong>

- 将 `discounts[0] = 100` 应用于 `prices[2] = 9`，则最终价格为 `9 * (100 - 100) / 100 = 0`。

- 将 `discounts[1] = 100` 应用于 `prices[0] = 7`，则最终价格为 `7 * (100 - 100) / 100 = 0`。

- `prices[1] = 3` 不使用折扣，因此价格仍为 3。

总价为 `0 + 0 + 3 = 3.00000`，这是可能得到的最小值。

<strong>提示：</strong>

- `1 <= prices.length, discounts.length <= 10⁵`

- `1 <= prices[i] <= 10⁵`

- `1 <= discounts[j] <= 100`

## 二、思考过程

先抓住题目的对象与目标：**应用折扣后的最低总价**。它被标记为「基础算法」，难度为「中等」。

第一层思考：先把输入、输出与约束形式化，再寻找可复用的子结构；用不变量约束每一步，最后检查边界与复杂度。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **综合算法**。形式化建模如下：

将问题抽象为状态空间 $(X,\to)$，解是一条从初始状态到目标状态的路径。若状态数为 $N$、平均分支为 $b$，朴素搜索代价约为 $O(b^d)$；利用记忆化或单调性可把已计算状态折叠为 $O(N)$。

![综合算法结构示意图](../assets/diagrams/general.svg)

*图：四步框架：形式化、建模、求解、验证。*

## 四、算法设计

1. 形式化输入输出
2. 选择状态表示
3. 迭代或递归求解
4. 验证边界

## 五、代码实现

```python3
class Solution:
    def minPrice(self, prices: list[int], discounts: list[int]) -> float:
        prices.sort(reverse=True); discounts.sort(reverse=True)
        total = sum(prices)
        save = 0.0
        for i in range(min(len(prices), len(discounts))):
            save += prices[i] * discounts[i] / 100
        return total - save

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 6 行：`for i in range(min(len(prices), len(discounts))):` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 8 行 `return total - save` |

代码的骨架是“维护 综合算法 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对状态数或递归深度归纳：初始状态正确；每次转移只依赖已证明正确的状态，终止时得到目标解。

## 八、复杂度分析

- **时间**：O(n)（线性扫描）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 输入为空
- 答案不存在
- 极端数据规模

## 十、算法地图

```mermaid
flowchart LR
    A["读题：应用折扣后的最低总价"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

