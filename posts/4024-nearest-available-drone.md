---
title: "4024. 最近的可用无人机"
problem_id: "4024"
slug: "nearest-available-drone"
difficulty: "简单"
category: "回溯与搜索"
tags: ["数组", "枚举"]
language: "Python 3"
source: "https://leetcode.cn/problems/nearest-available-drone/"
generated: "2026-12-05"
---

# 4024. 最近的可用无人机

> **难度**：简单　**主题**：数组 · 枚举　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/nearest-available-drone/)

## 一、题意与约束

给你一个二维整数数组 `drones`，其中 `drones[i] = [x<sub>i</sub>, y<sub>i</sub>, range<sub>i</sub>]` 表示第 `i<sup>th</sup>` 架无人机的横坐标、纵坐标和飞行范围。

另给你一个整数数组 `target = [tx, ty]`，表示目标的坐标。

如果无人机 `drones[i]` 的坐标与目标坐标之间的<strong>曼哈顿距离</strong><strong>小于或等于</strong>其 `range<sub>i</sub>`，则该无人机能够到达目标。

返回能够到达目标且与目标之间<strong>曼哈顿距离最小</strong>的无人机的<strong>下标</strong>。如果存在多个符合条件的无人机，则返回其中<strong>最小的下标</strong>。如果没有无人机能够到达目标，则返回 -1。

两个坐标 `(x<sub>i</sub>, y<sub>i</sub>)` 和 `(x<sub>j</sub>, y<sub>j</sub>)` 之间的<strong>曼哈顿距离</strong>为 `|x<sub>i</sub>- x<sub>j</sub>| + |y<sub>i</sub>- y<sub>j</sub>|`。

<strong>示例 1：</strong>

<strong>输入：</strong> drones = [[0,0,8],[2,2,9]], target = [3,4]

<strong>输出：</strong> 1

<strong>解释：</strong>

- `drones[0]` 与 `target` 之间的距离为 `|0 - 3| + |0 - 4| = 7`，没有超出其飞行范围 8。

- `drones[1]` 与 `target` 之间的距离为 `|2 - 3| + |2 - 4| = 3`，没有超出其飞行范围 9。

- 由于 `drones[1]` 是距离目标最近的无人机，因此答案为 1。

<strong>示例 2：</strong>

<strong>输入：</strong> drones = [[2,1,5],[4,4,5],[6,6,8]], target = [5,5]

<strong>输出：</strong> 1

<strong>解释：</strong>

- `drones[0]` 与 `target` 之间的距离为 `|2 - 5| + |1 - 5| = 7`，大于其飞行范围 5。

- `drones[1]` 与 `target` 之间的距离为 `|4 - 5| + |4 - 5| = 2`，没有超出其飞行范围 5。

- `drones[2]` 与 `target` 之间的距离为 `|6 - 5| + |6 - 5| = 2`，没有超出其飞行范围 8。

- `drones[1]` 和 `drones[2]` 都是距离目标最近的无人机。由于需要返回最小下标，因此答案为 1。

<strong>示例 3：</strong>

<strong>输入：</strong> drones = [[4,4,5]], target = [8,6]

<strong>输出：</strong> -1

<strong>解释：</strong>

- `drones[0]` 与 `target` 之间的距离为 `|4 - 8| + |4 - 6| = 6`，大于其飞行范围 5。

- 没有无人机能够到达目标，因此答案为 -1。

<strong>提示：</strong>

- `1 <= drones.length <= 100`

- `drones[i] = [x<sub>i</sub>, y<sub>i</sub>, range<sub>i</sub>]`

- `target = [tx, ty]`

- `-25 <= x<sub>i</sub>, y<sub>i</sub>, tx, ty <= 25`

- `1 <= range<sub>i</sub><= 100`

## 二、思考过程

先抓住题目的对象与目标：**最近的可用无人机**。它被标记为「数组、枚举」，难度为「简单」。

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
    def nearestDrone(self, drones: list[list[int]], target: list[int]) -> int:
        tx, ty = target
        best = -1; bestd = 10**18
        for i, (x, y, rng) in enumerate(drones):
            d = abs(x - tx) + abs(y - ty)
            if d <= rng and d < bestd:
                bestd = d; best = i
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 5 行：`for i, (x, y, rng) in enumerate(drones):` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 9 行 `return best` |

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
    A["读题：最近的可用无人机"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

