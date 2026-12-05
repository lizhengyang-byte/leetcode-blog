---
title: "1620. 网络信号最好的坐标"
problem_id: "1620"
slug: "coordinate-with-maximum-network-quality"
difficulty: "中等"
category: "回溯与搜索"
tags: ["数组", "枚举"]
language: "Python 3"
source: "https://leetcode.cn/problems/coordinate-with-maximum-network-quality/"
generated: "2026-12-05"
---

# 1620. 网络信号最好的坐标

> **难度**：中等　**主题**：数组 · 枚举　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/coordinate-with-maximum-network-quality/)

## 一、题意与约束

给你一个数组 `towers` 和一个整数 `radius` 。

数组 `towers` 中包含一些网络信号塔，其中 `towers[i] = [x<sub>i</sub>, y<sub>i</sub>, q<sub>i</sub>]` 表示第 `i` 个网络信号塔的坐标是 `(x<sub>i</sub>, y<sub>i</sub>)` 且信号强度参数为 `q<sub>i</sub>`<sub></sub>。所有坐标都是在 X-Y 坐标系内的 <strong>整数</strong> 坐标。两个坐标之间的距离用 <strong>欧几里得距离</strong> 计算。

整数 `radius` 表示一个塔 <strong>能到达</strong>的 <strong>最远距离</strong> 。如果一个坐标跟塔的距离在 `radius` 以内，那么该塔的信号可以到达该坐标。在这个范围以外信号会很微弱，所以 `radius` 以外的距离该塔是 <strong>不能到达的</strong> 。

如果第 `i` 个塔能到达 `(x, y)` ，那么该塔在此处的信号为 `⌊q<sub>i</sub>/ (1 + d)⌋` ，其中 `d` 是塔跟此坐标的距离。一个坐标的 <strong>信号强度</strong> 是所有 <strong>能到达</strong>该坐标的塔的信号强度之和。

请你返回数组 `[c<sub>x</sub>, c<sub>y</sub>]` ，表示 <strong>信号强度</strong> 最大的 <strong>整数</strong> 坐标点 `(c<sub>x</sub>, c<sub>y</sub>)` 。如果有多个坐标网络信号一样大，请你返回字典序最小的 <strong>非负</strong> 坐标。

<strong>注意：</strong>

- 坐标 `(x1, y1)` 字典序比另一个坐标 `(x2, y2)` 小，需满足以下条件之一：

- 要么 `x1 < x2` ，

- 要么 `x1 == x2` 且 `y1 < y2` 。

- `⌊val⌋` 表示小于等于 `val` 的最大整数（向下取整函数）。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/10/17/untitled-diagram.png)

```
输入：towers = [[1,2,5],[2,1,7],[3,1,9]], radius = 2
输出：[2,1]
解释：
坐标 (2, 1) 信号强度之和为 13
- 塔 (2, 1) 强度参数为 7 ，在该点强度为 ⌊7 / (1 + sqrt(0)⌋ = ⌊7⌋ = 7
- 塔 (1, 2) 强度参数为 5 ，在该点强度为 ⌊5 / (1 + sqrt(2)⌋ = ⌊2.07⌋ = 2
- 塔 (3, 1) 强度参数为 9 ，在该点强度为 ⌊9 / (1 + sqrt(1)⌋ = ⌊4.5⌋ = 4
没有别的坐标有更大的信号强度。
```

<strong>示例 2：</strong>

```
输入：towers = [[23,11,21]], radius = 9
输出：[23,11]
解释：由于仅存在一座信号塔，所以塔的位置信号强度最大。
```

<strong>示例 3：</strong>

```
输入：towers = [[1,2,13],[2,1,7],[0,1,9]], radius = 2
输出：[1,2]
解释：坐标 (1, 2) 的信号强度最大。
```

<strong>提示：</strong>

- `1 <= towers.length <= 50`

- `towers[i].length == 3`

- `0 <= x<sub>i</sub>, y<sub>i</sub>, q<sub>i</sub><= 50`

- `1 <= radius <= 50`

## 二、思考过程

先抓住题目的对象与目标：**网络信号最好的坐标**。它被标记为「数组、枚举」，难度为「中等」。

第一层思考：把解空间看成一棵决策树：每层做一个选择，进入下一层，失败则撤销选择。剪枝的本质是提前证明某个分支不可能产生更优解。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **回溯与搜索**。形式化建模如下：

解空间是一棵决策树，根为空选择，深度为决策步数。搜索复杂度为
$$O\left(\sum_{d=0}^{D} b_d\right),$$
其中 $b_d$ 是第 $d$ 层有效分支数。剪枝通过证明“该子树不可能优于当前界”来减少 $b_d$。

![回溯与搜索结构示意图](../assets/diagrams/backtrack.svg)

*图：决策树：进入分支、失败撤销、剪枝提前否定。*

## 四、算法设计

1. 确定每层决策
2. 尝试候选并递归
3. 失败撤销
4. 达到目标更新答案/剪枝

## 五、代码实现

```python3
class Solution:
    def bestCoordinate(self, towers, radius):
        best = 0
        bx = by = 0
        for x in range(0, 101):
            for y in range(0, 101):
                tot = 0
                for tx, ty, q in towers:
                    dx = tx - x
                    dy = ty - y
                    d2 = dx * dx + dy * dy
                    if d2 <= radius * radius:
                        d = d2 ** 0.5
                        tot += int(q / (1 + d))
                if tot > best:
                    best = tot
                    bx, by = x, y
        return [bx, by]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 5 行：`for x in range(0, 101):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 18 行 `return [bx, by]` |

代码的骨架是“维护 回溯与搜索 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

搜索树覆盖全部决策组合；撤销操作恢复现场，保证不同分支互不污染；剪枝只删除可证明不优的分支。

## 八、复杂度分析

- **时间**：O(搜索树节点数)，最坏指数级；需靠剪枝控制
- **空间**：O(递归深度) 及状态存储

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 撤销是否完整
- 重复分支剪枝
- 递归终止条件

## 十、算法地图

```mermaid
flowchart LR
    A["读题：网络信号最好的坐标"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

