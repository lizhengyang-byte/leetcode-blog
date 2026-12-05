---
title: "1648. 销售价值减少的颜色球"
problem_id: "1648"
slug: "sell-diminishing-valued-colored-balls"
difficulty: "中等"
category: "二分查找"
tags: ["贪心", "数组", "数学", "二分查找", "排序", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/sell-diminishing-valued-colored-balls/"
generated: "2026-12-05"
---

# 1648. 销售价值减少的颜色球

> **难度**：中等　**主题**：贪心 · 数组 · 数学 · 二分查找 · 排序 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/sell-diminishing-valued-colored-balls/)

## 一、题意与约束

你有一些球的库存 `inventory` ，里面包含着不同颜色的球。一个顾客想要 <strong>任意颜色</strong> 总数为 `orders` 的球。

这位顾客有一种特殊的方式衡量球的价值：每个球的价值是目前剩下的 <strong>同色球</strong> 的数目。比方说还剩下 `6` 个黄球，那么顾客买第一个黄球的时候该黄球的价值为 `6` 。这笔交易以后，只剩下 `5` 个黄球了，所以下一个黄球的价值为 `5` （也就是球的价值随着顾客购买同色球是递减的）

给你整数数组 `inventory` ，其中 `inventory[i]` 表示第 `i` 种颜色球一开始的数目。同时给你整数 `orders` ，表示顾客总共想买的球数目。你可以按照 <strong>任意顺序</strong> 卖球。

请你返回卖了 `orders` 个球以后 <strong>最大</strong> 总价值之和。由于答案可能会很大，请你返回答案对 `10⁹+ 7` <strong>取余数</strong> 的结果。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/11/08/jj.gif)

```
输入：inventory = [2,5], orders = 4
输出：14
解释：卖 1 个第一种颜色的球（价值为 2 )，卖 3 个第二种颜色的球（价值为 5 + 4 + 3）。
最大总和为 2 + 5 + 4 + 3 = 14 。
```

<strong>示例 2：</strong>

```
输入：inventory = [3,5], orders = 6
输出：19
解释：卖 2 个第一种颜色的球（价值为 3 + 2），卖 4 个第二种颜色的球（价值为 5 + 4 + 3 + 2）。
最大总和为 3 + 2 + 5 + 4 + 3 + 2 = 19 。
```

<strong>示例 3：</strong>

```
输入：inventory = [2,8,4,10,6], orders = 20
输出：110
```

<strong>示例 4：</strong>

```
输入：inventory = [1000000000], orders = 1000000000
输出：21
解释：卖 1000000000 次第一种颜色的球，总价值为 500000000500000000 。 500000000500000000 对 109 + 7 取余为 21 。
```

<strong>提示：</strong>

- `1 <= inventory.length <= 10⁵`

- `1 <= inventory[i] <= 10⁹`

- `1 <= orders <= min(sum(inventory[i]), 10⁹)`

## 二、思考过程

先抓住题目的对象与目标：**销售价值减少的颜色球**。它被标记为「贪心、数组、数学、二分查找」，难度为「中等」。

第一层思考：答案空间具有单调性：若某个候选可行，则比它更保守的候选也可行（或反之）。于是不必逐项枚举，只需维护一个始终包含答案的区间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **二分查找**。形式化建模如下：

设候选域为有序集合 $A$，谓词 $P:A\to\lbrace 0,1\rbrace$ 单调：$P(x)=1\Rightarrow P(y)=1\ (y\ge x)$。二分维护区间 $[L,R]$，并保持“答案始终在区间内”的不变量：
$$L\le x^{*}<R,\qquad mid=\left\lfloor\frac{L+R}{2}\right\rfloor.$$
每轮排除一半，区间长度满足 $R-L\le 2^{-t}(R_0-L_0)$，故至多 $O(\log n)$ 轮。

![二分查找结构示意图](../assets/diagrams/binary.svg)

*图：区间折半：每轮排除一半候选。*

## 四、算法设计

1. 确定单调谓词
2. 设定闭/半开区间
3. 循环折半并保持不变量
4. 返回边界答案

## 五、代码实现

```python3
class Solution:
    def maxProfit(self, inventory, orders):
        MOD = 10**9 + 7
        mx = max(inventory)
        def cnt_ge(t):
            return sum(max(0, v - t + 1) for v in inventory)
        lo, hi = 0, mx
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if cnt_ge(mid) >= orders:
                lo = mid
            else:
                hi = mid - 1
        t = lo
        total = 0
        sold = 0
        for v in inventory:
            if v > t:
                k = v - t
                total += (v + t + 1) * k // 2
                sold += k
        total += (orders - sold) * t
        return total % MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 6 行：`return sum(max(0, v - t + 1) for v in inventory)` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 6 行 `return sum(max(0, v - t + 1) for v in inventory)`；第 23 行 `return total % MOD` |

代码的骨架是“维护 二分查找 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

不变量：答案始终位于当前区间。折半时被排除的一半不可能含答案，归纳得区间收敛到唯一答案。

## 八、复杂度分析

- **时间**：O(log n) 量级（每次把候选区间折半）
- **空间**：O(1) 或 O(log n)（取决于是否保留辅助数组）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 区间取闭还是半开
- `mid` 是否可能死循环
- 谓词等号边界

## 十、算法地图

```mermaid
flowchart LR
    A["读题：销售价值减少的颜色球"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

