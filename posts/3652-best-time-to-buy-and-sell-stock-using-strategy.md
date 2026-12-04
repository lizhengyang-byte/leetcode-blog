---
title: "3652. 按策略买卖股票的最佳时机"
problem_id: "3652"
slug: "best-time-to-buy-and-sell-stock-using-strategy"
difficulty: "中等"
category: "滑动窗口"
tags: ["数组", "前缀和", "滑动窗口"]
language: "Python 3"
source: "https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-using-strategy/"
generated: "2026-12-04"
---

# 3652. 按策略买卖股票的最佳时机

> **难度**：中等　**主题**：数组 · 前缀和 · 滑动窗口　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-using-strategy/)

## 一、题意与约束

给你两个整数数组 `prices` 和 `strategy`，其中：

- `prices[i]` 表示第 `i` 天某股票的价格。

- `strategy[i]` 表示第 `i` 天的交易策略，其中：

- `-1` 表示买入一单位股票。

- `0` 表示持有股票。

- `1` 表示卖出一单位股票。

同时给你一个 <strong>偶数</strong>整数 `k`，你可以对 `strategy` 进行 <strong>最多一次</strong>修改。一次修改包括：

- 选择 `strategy` 中恰好 `k` 个 <strong>连续</strong>元素。

- 将前 `k / 2` 个元素设为 `0`（持有）。

- 将后 `k / 2` 个元素设为 `1`（卖出）。

<strong>利润</strong>定义为所有天数中 `strategy[i] * prices[i]` 的 <strong>总和</strong>。

返回你可以获得的 <strong>最大</strong>可能利润。

<strong>注意：</strong> 没有预算或股票持有数量的限制，因此所有买入和卖出操作均可行，无需考虑过去的操作。

<strong>示例 1：</strong>

<strong>输入：</strong> prices = [4,2,8], strategy = [-1,0,1], k = 2

<strong>输出：</strong> 10

<strong>解释：</strong>

| 修改 | 策略 | 利润计算 | 利润 |
| --- | --- | --- | --- |
| 原始 | [-1, 0, 1] | (-1 × 4) + (0 × 2) + (1 × 8) = -4 + 0 + 8 | 4 |
| 修改 [0, 1] | [0, 1, 1] | (0 × 4) + (1 × 2) + (1 × 8) = 0 + 2 + 8 | 10 |
| 修改 [1, 2] | [-1, 0, 1] | (-1 × 4) + (0 × 2) + (1 × 8) = -4 + 0 + 8 | 4 |

因此，最大可能利润是 10，通过修改子数组 `[0, 1]` 实现。

<strong>示例 2：</strong>

<strong>输入：</strong> prices = [5,4,3], strategy = [1,1,0], k = 2

<strong>输出：</strong> 9

<strong>解释：</strong>

| 修改 | 策略 | 利润计算 | 利润 |
| --- | --- | --- | --- |
| 原始 | [1, 1, 0] | (1 × 5) + (1 × 4) + (0 × 3) = 5 + 4 + 0 | 9 |
| 修改 [0, 1] | [0, 1, 0] | (0 × 5) + (1 × 4) + (0 × 3) = 0 + 4 + 0 | 4 |
| 修改 [1, 2] | [1, 0, 1] | (1 × 5) + (0 × 4) + (1 × 3) = 5 + 0 + 3 | 8 |

因此，最大可能利润是 9，无需任何修改即可达成。

<strong>提示：</strong>

- `2 <= prices.length == strategy.length <= 10⁵`

- `1 <= prices[i] <= 10⁵`

- `-1 <= strategy[i] <= 1`

- `2 <= k <= prices.length`

- `k` 是偶数

## 二、思考过程

先抓住题目的对象与目标：**按策略买卖股票的最佳时机**。它被标记为「数组、前缀和、滑动窗口」，难度为「中等」。

第一层思考：区间答案只依赖窗口内部状态。左右端点都单调向右，扩张时加入一个元素，收缩时移除一个元素，避免每次重算整个区间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **滑动窗口**。形式化建模如下：

窗口记为半开区间 $[l,r)$，维护不变量 $I(l,r)$。扩张时 $r\leftarrow r+1$，收缩时 $l\leftarrow l+1$。由于两个指针单调不减，总移动次数满足
$$\sum \Delta l+\sum \Delta r\le 2n,$$
因此整体是线性的。

![滑动窗口结构示意图](../assets/diagrams/window.svg)

*图：双指针窗口：左右端点单调右移。*

## 四、算法设计

1. 初始化左右指针与窗口状态
2. 右端扩张
3. 不合法时左端收缩
4. 每个合法窗口更新答案

## 五、代码实现

```python3
from typing import List

class Solution:
    def maxProfit(self, prices: List[int], strategy: List[int], k: int) -> int:
        n = len(prices)
        sp = [strategy[i] * prices[i] for i in range(n)]
        pre_sp = [0] * (n + 1)
        pre_p = [0] * (n + 1)
        for i in range(n):
            pre_sp[i + 1] = pre_sp[i] + sp[i]
            pre_p[i + 1] = pre_p[i] + prices[i]
        base = pre_sp[n]
        half = k // 2
        best = 0
        for l in range(0, n - k + 1):
            r = l + k
            delta = -(pre_sp[l + half] - pre_sp[l])                 + (pre_p[r] - pre_p[l + half])                 - (pre_sp[r] - pre_sp[l + half])
            if delta > best:
                best = delta
        return base + best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 6 行：`sp = [strategy[i] * prices[i] for i in range(n)]` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 20 行 `return base + best` |

代码的骨架是“维护 滑动窗口 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

扩张保持“候选窗口”性质，收缩移除不再可行的左端；两指针单调，故不遗漏任何合法区间。

## 八、复杂度分析

- **时间**：O(n)（左右指针各单调移动一次）
- **空间**：O(1) 或 O(k)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 窗口收缩的停止条件
- 空窗口是否合法
- 重复元素对窗口状态的影响

## 十、算法地图

```mermaid
flowchart LR
    A["读题：按策略买卖股票的最佳时机"] --> B["抽象：滑动窗口"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **滑动窗口** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

