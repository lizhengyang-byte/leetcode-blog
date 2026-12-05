---
title: "3394. 判断网格图能否被切割成块"
problem_id: "3394"
slug: "check-if-grid-can-be-cut-into-sections"
difficulty: "中等"
category: "排序与选择"
tags: ["数组", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/check-if-grid-can-be-cut-into-sections/"
generated: "2026-12-05"
---

# 3394. 判断网格图能否被切割成块

> **难度**：中等　**主题**：数组 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/check-if-grid-can-be-cut-into-sections/)

## 一、题意与约束

给你一个整数 `n` 表示一个 `n x n` 的网格图，坐标原点是这个网格图的左下角。同时给你一个二维坐标数组 `rectangles` ，其中 `rectangles[i]` 的格式为 `[start<sub>x</sub>, start<sub>y</sub>, end<sub>x</sub>, end<sub>y</sub>]` ，表示网格图中的一个矩形。每个矩形定义如下：

- `(start<sub>x</sub>, start<sub>y</sub>)`：矩形的左下角。

- `(end<sub>x</sub>, end<sub>y</sub>)`：矩形的右上角。

<strong>注意</strong> ，矩形相互之间不会重叠。你的任务是判断是否能找到两条 <strong>要么都垂直要么都水平</strong> 的 <strong>两条切割线</strong> ，满足：

- 切割得到的三个部分分别都 <strong>至少</strong> 包含一个矩形。

- 每个矩形都 <strong>恰好仅</strong> 属于一个切割得到的部分。

如果可以得到这样的切割，请你返回 `true` ，否则返回 `false` 。

<strong>示例 1：</strong>

<strong>输入：</strong>n = 5, rectangles = [[1,0,5,2],[0,2,2,4],[3,2,5,3],[0,4,4,5]]

<strong>输出：</strong>true

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/10/23/tt1drawio.png)

网格图如上所示，我们可以在 `y = 2` 和 `y = 4` 处进行水平切割，所以返回 true 。

<strong>示例 2：</strong>

<strong>输入：</strong>n = 4, rectangles = [[0,0,1,1],[2,0,3,4],[0,2,2,3],[3,0,4,3]]

<strong>输出：</strong>true

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/10/23/tc2drawio.png)

我们可以在 `x = 2` 和 `x = 3` 处进行竖直切割，所以返回 true 。

<strong>示例 3：</strong>

<strong>输入：</strong>n = 4, rectangles = [[0,2,2,4],[1,0,3,2],[2,2,3,4],[3,0,4,2],[3,2,4,4]]

<strong>输出：</strong>false

<strong>解释：</strong>

我们无法进行任何两条水平或者两条竖直切割并且满足题目要求，所以返回 false 。

<strong>提示：</strong>

- `3 <= n <= 10⁹`

- `3 <= rectangles.length <= 10⁵`

- `0 <= rectangles[i][0] < rectangles[i][2] <= n`

- `0 <= rectangles[i][1] < rectangles[i][3] <= n`

- 矩形之间两两不会有重叠。

## 二、思考过程

先抓住题目的对象与目标：**判断网格图能否被切割成块**。它被标记为「数组、排序」，难度为「中等」。

第一层思考：排序把无序集合变成可利用的单调结构；很多“第 k 小/相邻差/区间合并”问题在排序后只需一次线性扫描。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **排序与选择**。形式化建模如下：

排序建立全序关系 $\preceq$，使任意相邻元素满足 $a_i\preceq a_{i+1}$。比较排序的决策树下界为
$$T(n)\ge \log_2(n!)=\Theta(n\log n).$$
排序后，第 $k$ 小、相邻差与区间合并都可在线性扫描中解决。

![排序与选择结构示意图](../assets/diagrams/sort.svg)

*图：排序把无序集合变成单调序列。*

## 四、算法设计

1. 确定排序键
2. 排序或维护前 k
3. 线性扫描统计
4. 输出结果

## 五、代码实现

```python3
class Solution:
    def checkValidCuts(self, n: int, rectangles: List[List[int]]) -> bool:
        def check(lo, hi):
            rs = sorted((r[lo], r[hi]) for r in rectangles)
            groups = 1
            cur_end = rs[0][1]
            for s, e in rs[1:]:
                if s >= cur_end:
                    groups += 1
                    cur_end = e
                else:
                    cur_end = max(cur_end, e)
            return groups >= 3
        return check(0, 2) or check(1, 3)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 4 行：`rs = sorted((r[lo], r[hi]) for r in rectangles)` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 13 行 `return groups >= 3`；第 14 行 `return check(0, 2) or check(1, 3)` |

代码的骨架是“维护 排序与选择 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

比较排序的每次交换消除一个逆序；排序后全序成立。基于比较的决策树下界由 $n!$ 种可能排列推出。

## 八、复杂度分析

- **时间**：O(n log n)（比较排序）或 O(n + k)（计数排序）
- **空间**：O(n) 或 O(1)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 比较器是否满足全序
- 相同键的稳定性
- 第 k 小从 0 还是 1 开始

## 十、算法地图

```mermaid
flowchart LR
    A["读题：判断网格图能否被切割成块"] --> B["抽象：排序与选择"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **排序与选择** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

