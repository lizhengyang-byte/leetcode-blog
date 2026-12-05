---
title: "3562. 折扣价交易股票的最大利润"
problem_id: "3562"
slug: "maximum-profit-from-trading-stocks-with-discounts"
difficulty: "困难"
category: "动态规划"
tags: ["树", "深度优先搜索", "数组", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-profit-from-trading-stocks-with-discounts/"
generated: "2026-12-05"
---

# 3562. 折扣价交易股票的最大利润

> **难度**：困难　**主题**：树 · 深度优先搜索 · 数组 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-profit-from-trading-stocks-with-discounts/)

## 一、题意与约束

给你一个整数 `n`，表示公司中员工的数量。每位员工都分配了一个从 1 到 `n` 的唯一 ID ，其中员工 1 是 CEO，是每一个员工的直接或间接上司。另给你两个下标从<strong>1</strong>开始的整数数组 `present` 和 `future`，两个数组的长度均为 `n`，具体定义如下：

- `present[i]` 表示第 `i` 位员工今天可以购买股票的 <strong>当前价格</strong>。

- `future[i]` 表示第 `i` 位员工明天可以卖出股票的 <strong>预期价格</strong>。

公司的层级关系由二维整数数组 `hierarchy` 表示，其中 `hierarchy[i] = [u<sub>i</sub>, v<sub>i</sub>]` 表示员工 `u<sub>i</sub>` 是员工 `v<sub>i</sub>` 的直属上司。

此外，再给你一个整数 `budget`，表示可用于投资的总预算。

公司有一项折扣政策：如果某位员工的直属上司购买了公司的股票，那么该员工可以以 <strong>半价</strong>购买股票（即 `floor(present[v] / 2)`）。

请返回在不超过给定预算的情况下可以获得的 <strong>最大利润</strong>。

<strong>注意：</strong>

- 每只股票最多只能购买一次。

- 不能使用股票未来的收益来增加投资预算，购买只能依赖于 `budget`。

<strong>示例 1：</strong>

<strong>输入：</strong> n = 2, present = [1,2], future = [4,3], hierarchy = [[1,2]], budget = 3

<strong>输出：</strong> 5

<strong>解释：</strong>

![题面示意图](https://pic.leetcode.cn/1748074339-Jgupjx-screenshot-2025-04-10-at-053641.png)

- 员工 1 以价格 1 购买股票，获得利润 `4 - 1 = 3`。

- 由于员工 1 是员工 2 的直属上司，员工 2 可以以折扣价 `floor(2 / 2) = 1` 购买股票。

- 员工 2 以价格 1 购买股票，获得利润 `3 - 1 = 2`。

- 总购买成本为 `1 + 1 = 2 <= budget`，因此最大总利润为 `3 + 2 = 5`。

<strong>示例 2：</strong>

<strong>输入：</strong> n = 2, present = [3,4], future = [5,8], hierarchy = [[1,2]], budget = 4

<strong>输出：</strong> 4

<strong>解释：</strong>

![题面示意图](https://pic.leetcode.cn/1748074339-Jgupjx-screenshot-2025-04-10-at-053641.png)

- 员工 2 以价格 4 购买股票，获得利润 `8 - 4 = 4`。

- 由于两位员工无法同时购买，最大利润为 4。

<strong>示例 3：</strong>

<strong>输入：</strong> n = 3, present = [4,6,8], future = [7,9,11], hierarchy = [[1,2],[1,3]], budget = 10

<strong>输出：</strong> 10

<strong>解释：</strong>

![题面示意图](https://pic.leetcode.cn/1748074339-BkQeTc-image.png)

- 员工 1 以价格 4 购买股票，获得利润 `7 - 4 = 3`。

- 员工 3 可获得折扣价 `floor(8 / 2) = 4`，获得利润 `11 - 4 = 7`。

- 员工 1 和员工 3 的总购买成本为 `4 + 4 = 8 <= budget`，因此最大总利润为 `3 + 7 = 10`。

<strong>示例 4：</strong>

<strong>输入：</strong> n = 3, present = [5,2,3], future = [8,5,6], hierarchy = [[1,2],[2,3]], budget = 7

<strong>输出：</strong> 12

<strong>解释：</strong>

![题面示意图](https://pic.leetcode.cn/1748074339-XmAKtD-screenshot-2025-04-10-at-054114.png)

- 员工 1 以价格 5 购买股票，获得利润 `8 - 5 = 3`。

- 员工 2 可获得折扣价 `floor(2 / 2) = 1`，获得利润 `5 - 1 = 4`。

- 员工 3 可获得折扣价 `floor(3 / 2) = 1`，获得利润 `6 - 1 = 5`。

- 总成本为 `5 + 1 + 1 = 7 <= budget`，因此最大总利润为 `3 + 4 + 5 = 12`。

<strong>提示：</strong>

- `1 <= n <= 160`

- `present.length, future.length == n`

- `1 <= present[i], future[i] <= 50`

- `hierarchy.length == n - 1`

- `hierarchy[i] == [u<sub>i</sub>, v<sub>i</sub>]`

- `1 <= u<sub>i</sub>, v<sub>i</sub><= n`

- `u<sub>i</sub>!= v<sub>i</sub>`

- `1 <= budget <= 160`

- 没有重复的边。

- 员工 1 是所有员工的直接或间接上司。

- 输入的图 `hierarchy` 保证 <strong>无环</strong>。

## 二、思考过程

先抓住题目的对象与目标：**折扣价交易股票的最大利润**。它被标记为「树、深度优先搜索、数组、动态规划」，难度为「困难」。

第一层思考：把“求一个最优值/方案数”转成“求一组状态的值”。先确定最后一步从哪里来，再倒推状态转移；用表格保存重叠子问题的答案，避免重复搜索。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **动态规划**。形式化建模如下：

设状态集合为 $S$，$dp[s]$ 表示到达状态 $s$ 的最优值或方案数。转移写作
$$dp[s]=\operatorname*{opt}_{t\in \operatorname{pre}(s)}\lbrace dp[t]\oplus w(t,s)\rbrace,$$
其中 $\operatorname{pre}(s)$ 是前驱集合，$\oplus$ 依题意取加、取最小或计数相加。初始状态满足 $dp[s_0]=base$，最终答案是目标状态的值。

![动态规划结构示意图](../assets/diagrams/dp.svg)

*图：状态依赖图：先算前驱，再算当前状态。*

## 四、算法设计

1. 定义状态与答案的对应关系
2. 写出转移方程和初值
3. 按依赖顺序递推
4. 从目标状态取答案

## 五、代码实现

```python3
class Solution:
    def maxProfit(self, n: int, present: List[int], future: List[int], hierarchy: List[List[int]], budget: int) -> int:
        ch = [[] for _ in range(n + 1)]
        for u, v in hierarchy:
            ch[u].append(v)
        NEG = -10**18
        order = []
        st = [1]
        while st:
            u = st.pop(); order.append(u)
            for v in ch[u]: st.append(v)
        dp0 = [None] * (n + 1)
        dp1 = [None] * (n + 1)
        for u in reversed(order):
            m0 = [0] + [NEG] * budget
            m1 = [0] + [NEG] * budget
            for v in ch[u]:
                a0 = dp0[v]; a1 = dp1[v]
                new0 = [NEG] * (budget + 1)
                new1 = [NEG] * (budget + 1)
                for b in range(budget + 1):
                    if m0[b] > NEG:
                        for c in range(budget - b + 1):
                            if a0[c] > NEG and m0[b] + a0[c] > new0[b+c]:
                                new0[b+c] = m0[b] + a0[c]
                    if m1[b] > NEG:
                        for c in range(budget - b + 1):
                            if a1[c] > NEG and m1[b] + a1[c] > new1[b+c]:
                                new1[b+c] = m1[b] + a1[c]
                m0 = new0; m1 = new1
            p0 = present[u-1]; p1 = p0 // 2
            f = future[u-1]
            prof0 = f - p0; prof1 = f - p1
            d0 = m0[:]
            d1 = m0[:]
            for b in range(budget + 1):
                if b >= p0 and m1[b-p0] > NEG:
                    d0[b] = max(d0[b], m1[b-p0] + prof0)
                if b >= p1 and m1[b-p1] > NEG:
                    d1[b] = max(d1[b], m1[b-p1] + prof1)
            dp0[u] = d0; dp1[u] = d1
        return max(dp0[1])

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 10 处循环；首个循环在第 3 行：`ch = [[] for _ in range(n + 1)]` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 42 行 `return max(dp0[1])` |

代码的骨架是“维护 动态规划 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

归纳假设：所有前驱状态的最优值已正确。转移枚举了到达当前状态的最后一步，故不漏解；取最优或计数相加保持最优性/计数完备性。

## 八、复杂度分析

- **时间**：O(状态数 × 单状态转移数)，常见为 O(n)、O(n²) 或 O(n·W)
- **空间**：O(状态数)，可用滚动数组压缩

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 初始化是否覆盖空状态/长度为 1 的状态
- 转移顺序是否保证前驱先算
- 答案取最大值还是计数相加

## 十、算法地图

```mermaid
flowchart LR
    A["读题：折扣价交易股票的最大利润"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

