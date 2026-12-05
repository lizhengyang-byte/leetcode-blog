---
title: "3208. 交替组 II"
problem_id: "3208"
slug: "alternating-groups-ii"
difficulty: "中等"
category: "滑动窗口"
tags: ["数组", "滑动窗口"]
language: "Python 3"
source: "https://leetcode.cn/problems/alternating-groups-ii/"
generated: "2026-12-05"
---

# 3208. 交替组 II

> **难度**：中等　**主题**：数组 · 滑动窗口　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/alternating-groups-ii/)

## 一、题意与约束

给你一个整数数组 `colors` 和一个整数 `k` ，`colors`表示一个由红色和蓝色瓷砖组成的环，第 `i` 块瓷砖的颜色为 `colors[i]` ：

- `colors[i] == 0` 表示第 `i` 块瓷砖的颜色是 <strong>红色</strong> 。

- `colors[i] == 1` 表示第 `i` 块瓷砖的颜色是 <strong>蓝色</strong> 。

环中连续 `k` 块瓷砖的颜色如果是 <strong>交替</strong> 颜色（也就是说除了第一块和最后一块瓷砖以外，中间瓷砖的颜色与它<strong>左边</strong> 和 <strong>右边</strong> 的颜色都不同），那么它被称为一个 <strong>交替</strong> 组。

请你返回 <strong>交替</strong> 组的数目。

<strong>注意</strong> ，由于 `colors` 表示一个 <strong>环</strong> ，<strong>第一块</strong> 瓷砖和 <strong>最后一块</strong> 瓷砖是相邻的。

<strong>示例 1：</strong>

<strong>输入：</strong>colors = [0,1,0,1,0], k = 3

<strong>输出：</strong>3

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/06/19/screenshot-2024-05-28-183519.png)

交替组包括：

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/05/28/screenshot-2024-05-28-182448.png)

</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/05/28/screenshot-2024-05-28-182844.png)

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/05/28/screenshot-2024-05-28-183057.png)

</strong>

<strong>示例 2：</strong>

<strong>输入：</strong>colors = [0,1,0,0,1,0,1], k = 6

<strong>输出：</strong>2

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/06/19/screenshot-2024-05-28-183907.png)

交替组包括：

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/06/19/screenshot-2024-05-28-184128.png)

</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/06/19/screenshot-2024-05-28-184240.png)

<strong>示例 3：</strong>

<strong>输入：</strong>colors = [1,1,0,1], k = 4

<strong>输出：</strong>0

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/06/19/screenshot-2024-05-28-184516.png)

<strong>提示：</strong>

- `3 <= colors.length <= 10⁵`

- `0 <= colors[i] <= 1`

- `3 <= k <= colors.length`

## 二、思考过程

先抓住题目的对象与目标：**交替组 II**。它被标记为「数组、滑动窗口」，难度为「中等」。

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
    def numberOfAlternatingGroups(self, colors: List[int], k: int) -> int:
        n = len(colors)
        c = colors + colors[:k - 1]
        bad = [1 if c[i] == c[i + 1] else 0 for i in range(len(c) - 1)]
        pref = [0] * (len(bad) + 1)
        for i, b in enumerate(bad):
            pref[i + 1] = pref[i] + b
        ans = 0
        for i in range(n):
            if pref[i + k - 1] - pref[i] == 0:
                ans += 1
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 7 行：`bad = [1 if c[i] == c[i + 1] else 0 for i in range(len(c) - 1)]` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 15 行 `return ans` |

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
    A["读题：交替组 II"] --> B["抽象：滑动窗口"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **滑动窗口** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

