---
title: "3661. 可以被机器人摧毁的最大墙壁数目"
problem_id: "3661"
slug: "maximum-walls-destroyed-by-robots"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "二分查找", "动态规划", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-walls-destroyed-by-robots/"
generated: "2026-12-05"
---

# 3661. 可以被机器人摧毁的最大墙壁数目

> **难度**：困难　**主题**：数组 · 二分查找 · 动态规划 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-walls-destroyed-by-robots/)

## 一、题意与约束

一条无限长的直线上分布着一些机器人和墙壁。给你整数数组 `robots` ，`distance` 和 `walls`：

- `robots[i]` 是第 `i` 个机器人的位置。

- `distance[i]` 是第 `i` 个机器人的子弹可以行进的 <strong>最大</strong>距离。

- `walls[j]` 是第 `j` 堵墙的位置。

每个机器人有 <strong>一颗</strong>子弹，可以向左或向右发射，最远距离为 `distance[i]` 米。

子弹会摧毁其射程内路径上的每一堵墙。机器人是固定的障碍物：如果子弹在到达墙壁前击中另一个机器人，它会 <strong>立即</strong>在该机器人处停止，无法继续前进。

返回机器人可以摧毁墙壁的 <strong>最大</strong>数量。

注意：

- 墙壁和机器人可能在同一位置；该位置的墙壁可以被该位置的机器人摧毁。

- 机器人不会被子弹摧毁。

<strong>示例 1:</strong>

<strong>输入:</strong> robots = [4], distance = [3], walls = [1,10]

<strong>输出:</strong> 1

<strong>解释:</strong>

- `robots[0] = 4` 向 <strong>左</strong>发射，`distance[0] = 3`，覆盖范围 `[1, 4]`，摧毁了 `walls[0] = 1`。

- 因此，答案是 1。

<strong>示例 2:</strong>

<strong>输入:</strong> robots = [10,2], distance = [5,1], walls = [5,2,7]

<strong>输出:</strong> 3

<strong>解释:</strong>

- `robots[0] = 10` 向 <strong>左</strong>发射，`distance[0] = 5`，覆盖范围 `[5, 10]`，摧毁了 `walls[0] = 5` 和 `walls[2] = 7`。

- `robots[1] = 2` 向 <strong>左</strong>发射，`distance[1] = 1`，覆盖范围 `[1, 2]`，摧毁了 `walls[1] = 2`。

- 因此，答案是 3。

<strong>示例 3:</strong>

<strong>输入:</strong> robots = [1,2], distance = [100,1], walls = [10]

<strong>输出:</strong> 0

<strong>解释:</strong>

在这个例子中，只有 `robots[0]` 能够到达墙壁，但它向 <strong>右</strong>的射击被 `robots[1]` 挡住了，因此答案是 0。

<strong>提示:</strong>

- `1 <= robots.length == distance.length <= 10⁵`

- `1 <= walls.length <= 10⁵`

- `1 <= robots[i], walls[j] <= 10⁹`

- `1 <= distance[i] <= 10⁵`

- `robots` 中的所有值都是 <strong>互不相同</strong>的

- `walls` 中的所有值都是 <strong>互不相同</strong>的

## 二、思考过程

先抓住题目的对象与目标：**可以被机器人摧毁的最大墙壁数目**。它被标记为「数组、二分查找、动态规划、排序」，难度为「困难」。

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
from typing import List
from bisect import bisect_left, bisect_right

class Solution:
    def maxWalls(self, robots: List[int], distance: List[int], walls: List[int]) -> int:
        pairs = sorted(zip(robots, distance))
        rs = [p[0] for p in pairs]
        ds = [p[1] for p in pairs]
        w = sorted(walls)
        n = len(rs)

        base = 0
        for r in rs:
            k = bisect_left(w, r)
            if k < len(w) and w[k] == r:
                base += 1

        # first robot firing left
        dpL = bisect_right(w, rs[0] - 1) - bisect_left(w, rs[0] - ds[0])
        dpR = 0

        for i in range(1, n):
            a, b = rs[i - 1], rs[i]
            li = bisect_right(w, a)
            hi = bisect_left(w, b)
            # previous robot shooting right, up to a + d
            p_end = bisect_right(w, a + ds[i - 1])
            if p_end > hi:
                p_end = hi
            cov_prev = p_end - li
            # current robot shooting left, from b - d
            c_start = bisect_left(w, b - ds[i])
            if c_start < li:
                c_start = li
            cov_cur = hi - c_start
            ov_start = bisect_left(w, b - ds[i], li, hi)
            ov_end = bisect_right(w, a + ds[i - 1], li, hi)
            overlap = ov_end - ov_start if ov_end > ov_start else 0
            union = cov_prev + cov_cur - overlap

            nL = dpL + cov_cur
            cand = dpR + union
            if cand > nL:
                nL = cand
            nR = dpL
            candR = dpR + cov_prev
            if candR > nR:
                nR = candR
            dpL, dpR = nL, nR

        tail = bisect_right(w, rs[-1] + ds[-1]) - bisect_right(w, rs[-1])
        return base + max(dpL, dpR + tail)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 7 行：`rs = [p[0] for p in pairs]` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 52 行 `return base + max(dpL, dpR + tail)` |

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
    A["读题：可以被机器人摧毁的最大墙壁数目"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

