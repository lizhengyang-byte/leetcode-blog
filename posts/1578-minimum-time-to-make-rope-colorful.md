---
title: "1578. 使绳子变成彩色的最短时间"
problem_id: "1578"
slug: "minimum-time-to-make-rope-colorful"
difficulty: "中等"
category: "动态规划"
tags: ["贪心", "数组", "字符串", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-time-to-make-rope-colorful/"
generated: "2026-12-05"
---

# 1578. 使绳子变成彩色的最短时间

> **难度**：中等　**主题**：贪心 · 数组 · 字符串 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-time-to-make-rope-colorful/)

## 一、题意与约束

Alice 把 `n` 个气球排列在一根绳子上。给你一个下标从 <strong>0</strong> 开始的字符串 `colors` ，其中 `colors[i]` 是第 `i` 个气球的颜色。

Alice 想要把绳子装扮成 <strong>五颜六色的</strong> ，且她不希望两个连续的气球涂着相同的颜色，所以她喊来 Bob 帮忙。Bob 可以从绳子上移除一些气球使绳子变成 <strong>彩色</strong> 。给你一个 <strong>下标从 0 开始</strong>的整数数组 `neededTime` ，其中 `neededTime[i]` 是 Bob 从绳子上移除第 `i` 个气球需要的时间（以秒为单位）。

返回 Bob 使绳子变成 <strong>彩色</strong> 需要的 <strong>最少时间</strong> 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/12/13/ballon1.jpg)

```
输入：colors = "abaac", neededTime = [1,2,3,4,5]
输出：3
解释：在上图中，'a' 是蓝色，'b' 是红色且 'c' 是绿色。
Bob 可以移除下标 2 的蓝色气球。这将花费 3 秒。
移除后，不存在两个连续的气球涂着相同的颜色。总时间 = 3 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/12/13/balloon2.jpg)

```
输入：colors = "abc", neededTime = [1,2,3]
输出：0
解释：绳子已经是彩色的，Bob 不需要从绳子上移除任何气球。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/12/13/balloon3.jpg)

```
输入：colors = "aabaa", neededTime = [1,2,3,4,1]
输出：2
解释：Bob 会移除下标 0 和下标 4 处的气球。这两个气球各需要 1 秒来移除。
移除后，不存在两个连续的气球涂着相同的颜色。总时间 = 1 + 1 = 2 。
```

<strong>提示：</strong>

- `n == colors.length == neededTime.length`

- `1 <= n <= 10⁵`

- `1 <= neededTime[i] <= 10⁴`

- `colors` 仅由小写英文字母组成

## 二、思考过程

先抓住题目的对象与目标：**使绳子变成彩色的最短时间**。它被标记为「贪心、数组、字符串、动态规划」，难度为「中等」。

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
    def minCost(self, colors, neededTime):
        total = 0
        i = 0
        n = len(colors)
        while i < n:
            j = i
            ssum = 0
            mx = 0
            while j < n and colors[j] == colors[i]:
                ssum += neededTime[j]
                mx = max(mx, neededTime[j])
                j += 1
            total += ssum - mx
            i = j
        return total

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 6 行：`while i < n:` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 16 行 `return total` |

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
    A["读题：使绳子变成彩色的最短时间"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

