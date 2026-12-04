---
title: "4127. 最大广告牌收益"
problem_id: "4127"
slug: "maximum-billboard-revenue"
difficulty: "中等"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-billboard-revenue/"
generated: "2026-12-04"
---

# 4127. 最大广告牌收益

> **难度**：中等　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-billboard-revenue/)

## 一、题意与约束

给你一个 <strong>严格递增</strong>的整数数组 `positions`，其中 `positions[i]` 是城市 `i` 在一条直线上的位置，以及一个整数数组 `revenue`，其中 `revenue[i]` 是在城市 `i` 建造普通广告牌所能获得的收益。

同时给你两个整数 `gap` 和 `boost`。

你可以在每个城市 <strong>最多</strong>建造一个广告牌。任意两个广告牌之间的距离必须 <strong>至少</strong>为 `gap`，其中城市 `i` 和城市 `j` 之间的距离为 `abs(positions[i] - positions[j])`。

你 <strong>最多</strong>可以将其中一个建造的广告牌设为 <strong>数字广告牌</strong>。在城市 `i` 的数字广告牌可以获得 `boost * revenue[i]` 的收益，而不是 `revenue[i]`，但它与任何其他广告牌之间的距离必须 <strong>至少</strong>为 `2 * gap`。

返回所能获得的 <strong>最大</strong>总收益。

如果一个数组的每个元素都 <strong>严格大于</strong>它 <strong>前一个</strong>元素（如果存在），则称该数组是 <strong>严格递增</strong>的。

<strong>示例 1:</strong>

<strong>输入:</strong> positions = [1,5,9], revenue = [2,3,4], gap = 4, boost = 2

<strong>输出:</strong> 10

<strong>解释:</strong>

- 在 `positions[2] = 9` 建造一个数字广告牌，获得收益 `boost * revenue[2] = 2 * 4 = 8`。

- 其他所有广告牌必须距离它至少 `2 * gap = 8`：

- `positions[2] - positions[1] = 9 - 5 = 4`，小于 8，因此不在该城市建广告牌。

- `positions[2] - positions[0] = 9 - 1 = 8`，可以建造广告牌。

- 在 `positions[0] = 1` 建造一个普通广告牌，获得收益 `revenue[0] = 2`。

- 总收益为 `8 + 2 = 10`。

<strong>示例 2:</strong>

<strong>输入:</strong> positions = [1,3,5], revenue = [2,6,3], gap = 2, boost = 2

<strong>输出:</strong> 12

<strong>解释:</strong>

- 在 `positions[1] = 3` 建造一个数字广告牌，获得收益 `boost * revenue[1] = 2 * 6 = 12`。

- 其他所有广告牌必须距离它至少 `2 * gap = 4`：

- `positions[1] - positions[0] = 3 - 1 = 2`，小于 4，因此不在该城市建广告牌。

- `positions[2] - positions[1] = 5 - 3 = 2`，小于 4，因此不在该城市建广告牌。

- 总收益为 12，来自这单个广告牌。

<strong>示例 3:</strong>

<strong>输入:</strong> positions = [1,3,5], revenue = [2,3,2], gap = 2, boost = 2

<strong>输出:</strong> 7

<strong>解释:</strong>

- 在所有三个城市都建造普通广告牌，这是允许的，因为不需要数字广告牌：

- `positions[1] - positions[0] = 3 - 1 = 2`，至少为 `gap = 2`。

- `positions[2] - positions[1] = 5 - 3 = 2`，至少为 `gap = 2`。

- 总收益为 `2 + 3 + 2 = 7`。

<strong>提示:</strong>

- `1 <= positions.length == revenue.length <= 10⁵`

- `1 <= positions[i], revenue[i] <= 10⁵`

- `1 <= gap, boost <= 10⁵`

- `positions` 按严格递增顺序排序

## 二、思考过程

先抓住题目的对象与目标：**最大广告牌收益**。它被标记为「基础算法」，难度为「中等」。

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
import bisect

class Solution:
    def maxRevenue(self, positions: list[int], revenue: list[int], gap: int, boost: int) -> int:
        n = len(positions)
        f = [0] * n
        for i in range(n):
            j = bisect.bisect_right(positions, positions[i] - gap) - 1
            prev = f[j] if j >= 0 else 0
            cand = revenue[i] + prev
            f[i] = max(f[i - 1] if i > 0 else 0, cand)
        pre = f[:]
        for i in range(1, n):
            pre[i] = max(pre[i - 1], pre[i])
        g = [0] * n
        for i in range(n - 1, -1, -1):
            j = bisect.bisect_left(positions, positions[i] + gap)
            nxt = g[j] if j < n else 0
            cand = revenue[i] + nxt
            g[i] = max(g[i + 1] if i + 1 < n else 0, cand)
        ans = pre[n - 1]
        two = 2 * gap
        for i in range(n):
            L = bisect.bisect_right(positions, positions[i] - two) - 1
            left = pre[L] if L >= 0 else 0
            R = bisect.bisect_left(positions, positions[i] + two)
            right = g[R] if R < n else 0
            ans = max(ans, boost * revenue[i] + left + right)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 7 行：`for i in range(n):` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 29 行 `return ans` |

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
    A["读题：最大广告牌收益"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

