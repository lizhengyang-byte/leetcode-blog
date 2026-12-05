---
title: "4025. 交通灯的最大等待时间"
problem_id: "4025"
slug: "minimize-the-maximum-waiting-time-at-synchronized-traffic-lights"
difficulty: "中等"
category: "数组与序列"
tags: ["贪心", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimize-the-maximum-waiting-time-at-synchronized-traffic-lights/"
generated: "2026-12-05"
---

# 4025. 交通灯的最大等待时间

> **难度**：中等　**主题**：贪心 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimize-the-maximum-waiting-time-at-synchronized-traffic-lights/)

## 一、题意与约束

给你一个整数 `period` 和一个整数数组 `lights`，其中 `lights[i]` 表示第 `i<sup>th</sup>` 个交通信号灯绿灯阶段的持续时间（单位为秒）。

在时间 0，所有交通信号灯均从绿灯阶段开始运行。它们的周期是同步的：所有交通信号灯会同时开始新的周期，并且每个周期的持续时间<strong>恰好</strong>为 `period` 秒。因此，第 `i<sup>th</sup>` 个交通信号灯的红灯阶段持续 `period - lights[i]` 秒。

另给你一个整数数组 `arrivalTime`，其中 `arrivalTime[j]` 表示第 `j<sup>th</sup>` 辆汽车的到达时间（单位为秒）。

每辆汽车必须被分配到<strong>恰好一个</strong>交通信号灯。多辆汽车可以被分配到同一个交通信号灯。绿灯亮起时，任意数量的汽车都可以同时通过同一个交通信号灯。汽车之间不会互相阻挡或造成延误。

对于被分配到第 `i<sup>th</sup>` 个交通信号灯的汽车 `j`，令 `r = arrivalTime[j] % period`。如果 `r < lights[i]`，则其等待时间为 0。否则，其等待时间为 `period - r`。

一种分配方案的<strong>惩罚值</strong>是所有汽车等待时间中的<strong>最大值</strong>。

返回一个整数，表示可能得到的<strong>最小惩罚值</strong>。

<strong>示例 1：</strong>

<strong>输入：</strong> period = 8, lights = [2,3], arrivalTime = [2,5,8,11]

<strong>输出：</strong> 5

<strong>解释：</strong>

一种最优方案如下：

- 将 `arrivalTime[0]` 分配给满足 `lights[1] = 3` 的交通信号灯。此时，`r = 2 % 8 = 2`。由于 `2 < 3`，等待时间为 0。

- 将 `arrivalTime[1]` 分配给满足 `lights[0] = 2` 的交通信号灯。此时，`r = 5 % 8 = 5`。由于 `5 >= 2`，等待时间为 `8 - 5 = 3`。

- 将 `arrivalTime[2]` 分配给满足 `lights[0] = 2` 的交通信号灯。此时，`r = 8 % 8 = 0`。由于 `0 < 2`，等待时间为 0。

- 将 `arrivalTime[3]` 分配给满足 `lights[0] = 2` 的交通信号灯。此时，`r = 11 % 8 = 3`。由于 `3 >= 2`，等待时间为 `8 - 3 = 5`。

该分配方案的惩罚值为 5，这是可能得到的最小值。也可能存在其他最优分配方案。

<strong>示例 2：</strong>

<strong>输入：</strong> period = 10, lights = [3,6,8], arrivalTime = [4,9,15]

<strong>输出：</strong> 1

<strong>解释：</strong>

一种最优方案如下：

- 将 `arrivalTime[0]` 分配给满足 `lights[2] = 8` 的交通信号灯。此时，`r = 4 % 10 = 4`。由于 `4 < 8`，等待时间为 0。

- 将 `arrivalTime[1]` 分配给满足 `lights[2] = 8` 的交通信号灯。此时，`r = 9 % 10 = 9`。由于 `9 >= 8`，等待时间为 `10 - 9 = 1`。

- 将 `arrivalTime[2]` 分配给满足 `lights[2] = 8` 的交通信号灯。此时，`r = 15 % 10 = 5`。由于 `5 < 8`，等待时间为 0。

该分配方案的惩罚值为 1，这是可能得到的最小值。

<strong>示例 3：</strong>

<strong>输入：</strong> period = 5, lights = [2], arrivalTime = [2,3,4,5,6]

<strong>输出：</strong> 3

<strong>解释：</strong>

一种最优方案如下：

- 将 `arrivalTime[0]` 分配给满足 `lights[0] = 2` 的交通信号灯。此时，`r = 2 % 5 = 2`。由于 `2 >= 2`，等待时间为 `5 - 2 = 3`。

- 将 `arrivalTime[1]` 分配给满足 `lights[0] = 2` 的交通信号灯。此时，`r = 3 % 5 = 3`。由于 `3 >= 2`，等待时间为 `5 - 3 = 2`。

- 将 `arrivalTime[2]` 分配给满足 `lights[0] = 2` 的交通信号灯。此时，`r = 4 % 5 = 4`。由于 `4 >= 2`，等待时间为 `5 - 4 = 1`。

- 将 `arrivalTime[3]` 分配给满足 `lights[0] = 2` 的交通信号灯。此时，`r = 5 % 5 = 0`。由于 `0 < 2`，等待时间为 0。

- 将 `arrivalTime[4]` 分配给满足 `lights[0] = 2` 的交通信号灯。此时，`r = 6 % 5 = 1`。由于 `1 < 2`，等待时间为 0。

该分配方案的惩罚值为 3，这是可能得到的最小值。

<strong>提示：</strong>

- `2 <= period <= 10⁹`

- `1 <= lights.length <= 10⁴`

- `1 <= lights[i] <= period - 1`

- `1 <= arrivalTime.length <= 10⁵`

- `1 <= arrivalTime[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**交通灯的最大等待时间**。它被标记为「贪心、数组」，难度为「中等」。

第一层思考：数组问题的第一抓手是下标与区间。先明确要维护的是前缀、后缀、窗口还是差分，再决定扫描方向。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **数组与序列**。形式化建模如下：

数组 $a_0,\ldots,a_{n-1}$ 的前缀和定义为
$$S_i=\sum_{j<i}a_j,\qquad \sum_{j=l}^{r-1}a_j=S_r-S_l.$$
差分是其逆运算：区间加 $x$ 只需修改 $d_l+=x,\ d_r-=x$，最后前缀还原。

![数组与序列结构示意图](../assets/diagrams/array.svg)

*图：前缀和：区间和化为两个前缀之差。*

## 四、算法设计

1. 确定扫描方向
2. 维护前缀/差分/窗口
3. 逐元素更新
4. 输出区间结果

## 五、代码实现

```python3
class Solution:
    def minPenalty(self, period: int, lights: list[int], arrivalTime: list[int]) -> int:
        maxL = max(lights)
        ans = 0
        for at in arrivalTime:
            r = at % period
            if r >= maxL:
                ans = max(ans, period - r)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 5 行：`for at in arrivalTime:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 9 行 `return ans` |

代码的骨架是“维护 数组与序列 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

前缀和归纳：$S_{i+1}=S_i+a_i$，故任意区间和可由两个前缀相减得到；差分与前缀互为逆运算。

## 八、复杂度分析

- **时间**：O(n)（线性扫描）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空数组
- 单元素
- 下标越界与负数下标

## 十、算法地图

```mermaid
flowchart LR
    A["读题：交通灯的最大等待时间"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

