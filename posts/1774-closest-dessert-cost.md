---
title: "1774. 最接近目标价格的甜点成本"
problem_id: "1774"
slug: "closest-dessert-cost"
difficulty: "中等"
category: "动态规划"
tags: ["数组", "动态规划", "回溯", "背包问题", "混合背包"]
language: "Python 3"
source: "https://leetcode.cn/problems/closest-dessert-cost/"
generated: "2026-12-05"
---

# 1774. 最接近目标价格的甜点成本

> **难度**：中等　**主题**：数组 · 动态规划 · 回溯 · 背包问题 · 混合背包　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/closest-dessert-cost/)

## 一、题意与约束

你打算做甜点，现在需要购买配料。目前共有 `n` 种冰激凌基料和 `m` 种配料可供选购。而制作甜点需要遵循以下几条规则：

- 必须选择 <strong>一种</strong> 冰激凌基料。

- 可以添加 <strong>一种或多种</strong> 配料，也可以不添加任何配料。

- 每种类型的配料 <strong>最多两份</strong> 。

给你以下三个输入：

- `baseCosts` ，一个长度为 `n` 的整数数组，其中每个 `baseCosts[i]` 表示第 `i` 种冰激凌基料的价格。

- `toppingCosts`，一个长度为 `m` 的整数数组，其中每个 `toppingCosts[i]` 表示 <strong>一份</strong> 第 `i` 种冰激凌配料的价格。

- `target` ，一个整数，表示你制作甜点的目标价格。

你希望自己做的甜点总成本尽可能接近目标价格 `target` 。

返回最接近<em></em>`target` 的甜点成本。如果有多种方案，返回 <strong>成本相对较低</strong> 的一种。

<strong>示例 1：</strong>

```
输入：baseCosts = [1,7], toppingCosts = [3,4], target = 10
输出：10
解释：考虑下面的方案组合（所有下标均从 0 开始）：
- 选择 1 号基料：成本 7
- 选择 1 份 0 号配料：成本 1 x 3 = 3
- 选择 0 份 1 号配料：成本 0 x 4 = 0
总成本：7 + 3 + 0 = 10 。
```

<strong>示例 2：</strong>

```
输入：baseCosts = [2,3], toppingCosts = [4,5,100], target = 18
输出：17
解释：考虑下面的方案组合（所有下标均从 0 开始）：
- 选择 1 号基料：成本 3
- 选择 1 份 0 号配料：成本 1 x 4 = 4
- 选择 2 份 1 号配料：成本 2 x 5 = 10
- 选择 0 份 2 号配料：成本 0 x 100 = 0
总成本：3 + 4 + 10 + 0 = 17 。不存在总成本为 18 的甜点制作方案。
```

<strong>示例 3：</strong>

```
输入：baseCosts = [3,10], toppingCosts = [2,5], target = 9
输出：8
解释：可以制作总成本为 8 和 10 的甜点。返回 8 ，因为这是成本更低的方案。
```

<strong>示例 4：</strong>

```
输入：baseCosts = [10], toppingCosts = [1], target = 1
输出：10
解释：注意，你可以选择不添加任何配料，但你必须选择一种基料。
```

<strong>提示：</strong>

- `n == baseCosts.length`

- `m == toppingCosts.length`

- `1 <= n, m <= 10`

- `1 <= baseCosts[i], toppingCosts[i] <= 10⁴`

- `1 <= target <= 10⁴`

## 二、思考过程

先抓住题目的对象与目标：**最接近目标价格的甜点成本**。它被标记为「数组、动态规划、回溯、背包问题」，难度为「中等」。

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
    def closestCost(self, baseCosts, toppingCosts, target):
        self.best = None
        m = len(toppingCosts)
        def better(cand):
            if self.best is None:
                return True
            d1 = abs(cand - target)
            d2 = abs(self.best - target)
            return d1 < d2 or (d1 == d2 and cand < self.best)
        def dfs(i, total):
            if total > target:
                d = total - target
                if self.best is not None and d > abs(self.best - target):
                    return
            if i == m:
                if better(total):
                    self.best = total
                return
            for cnt in range(3):
                dfs(i + 1, total + toppingCosts[i] * cnt)
        for b in baseCosts:
            dfs(0, b)
        return self.best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 20 行：`for cnt in range(3):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 搜索函数展开状态空间 |
| 返回 | 第 7 行 `return True`；第 10 行 `return d1 < d2 or (d1 == d2 and cand < self.best)` |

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
    A["读题：最接近目标价格的甜点成本"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

