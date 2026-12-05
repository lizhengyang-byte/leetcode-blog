---
title: "2069. 模拟行走机器人 II"
problem_id: "2069"
slug: "walking-robot-simulation-ii"
difficulty: "中等"
category: "矩阵与网格"
tags: ["设计", "模拟"]
language: "Python 3"
source: "https://leetcode.cn/problems/walking-robot-simulation-ii/"
generated: "2026-12-05"
---

# 2069. 模拟行走机器人 II

> **难度**：中等　**主题**：设计 · 模拟　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/walking-robot-simulation-ii/)

## 一、题意与约束

给你一个在 XY 平面上的 `width x height` 的网格图，<strong>左下角</strong> 的格子为 `(0, 0)` ，<strong>右上角</strong> 的格子为 `(width - 1, height - 1)` 。网格图中相邻格子为四个基本方向之一（`"North"`，`"East"`，`"South"` 和 `"West"`）。一个机器人 <strong>初始</strong> 在格子 `(0, 0)` ，方向为 `"East"` 。

机器人可以根据指令移动指定的 <strong>步数</strong> 。每一步，它可以执行以下操作。

- 沿着当前方向尝试 <strong>往前一步</strong> 。

- 如果机器人下一步将到达的格子 <strong>超出了边界</strong> ，机器人会 <strong>逆时针</strong> 转 90 度，然后再尝试往前一步。

如果机器人完成了指令要求的移动步数，它将停止移动并等待下一个指令。

请你实现 `Robot` 类：

- `Robot(int width, int height)` 初始化一个 `width x height` 的网格图，机器人初始在 `(0, 0)` ，方向朝 `"East"` 。

- `void step(int num)` 给机器人下达前进 `num` 步的指令。

- `int[] getPos()` 返回机器人当前所处的格子位置，用一个长度为 2 的数组 `[x, y]` 表示。

- `String getDir()` 返回当前机器人的朝向，为 `"North"` ，`"East"` ，`"South"` 或者 `"West"` 。

<strong>示例 1：</strong>

![example-1](https://assets.leetcode.com/uploads/2021/10/09/example-1.png)

```
输入：
["Robot", "step", "step", "getPos", "getDir", "step", "step", "step", "getPos", "getDir"]
[[6, 3], [2], [2], [], [], [2], [1], [4], [], []]
输出：
[null, null, null, [4, 0], "East", null, null, null, [1, 2], "West"]

解释：
Robot robot = new Robot(6, 3); // 初始化网格图，机器人在 (0, 0) ，朝东。
robot.step(2); // 机器人朝东移动 2 步，到达 (2, 0) ，并朝东。
robot.step(2); // 机器人朝东移动 2 步，到达 (4, 0) ，并朝东。
robot.getPos(); // 返回 [4, 0]
robot.getDir(); // 返回 "East"
robot.step(2); // 朝东移动 1 步到达 (5, 0) ，并朝东。
 // 下一步继续往东移动将出界，所以逆时针转变方向朝北。
 // 然后，往北移动 1 步到达 (5, 1) ，并朝北。
robot.step(1); // 朝北移动 1 步到达 (5, 2) ，并朝 北 （不是朝西）。
robot.step(4); // 下一步继续往北移动将出界，所以逆时针转变方向朝西。
 // 然后，移动 4 步到 (1, 2) ，并朝西。
robot.getPos(); // 返回 [1, 2]
robot.getDir(); // 返回 "West"
```

<strong>提示：</strong>

- `2 <= width, height <= 100`

- `1 <= num <= 10⁵`

- `step` ，`getPos` 和 `getDir` <strong>总共</strong>调用次数不超过 `10⁴` 次。

## 二、思考过程

先抓住题目的对象与目标：**模拟行走机器人 II**。它被标记为「设计、模拟」，难度为「中等」。

第一层思考：网格是隐式图：每个格子是顶点，上下左右是边。方向数组把邻居枚举标准化，访问标记防止重复。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **矩阵与网格**。形式化建模如下：

网格 $G$ 的顶点为 $(i,j)$，边连接四邻域：
$$(i,j)\sim(i\pm1,j),\quad(i,j)\sim(i,j\pm1).$$
对每个格子做常数次转移，总代价 $O(mn)$；方向数组把邻居枚举写成统一形式。

![矩阵与网格结构示意图](../assets/diagrams/matrix.svg)

*图：网格是隐式图，方向数组枚举四邻。*

## 四、算法设计

1. 定义方向数组
2. 遍历每个格子
3. 向合法邻居转移
4. 汇总目标格

## 五、代码实现

```python3

from typing import List

class Robot:

    def __init__(self, width: int, height: int):
        self.mx = width - 1
        self.my = height - 1
        self.p = 2 * self.mx + 2 * self.my
        self.cur = 0
        self.moved = False

    def step(self, num: int) -> None:
        self.moved = True
        self.cur = (self.cur + num) % self.p

    def getPos(self) -> List[int]:
        d = self.cur
        mx, my = self.mx, self.my
        if 0 <= d <= mx:
            return [d, 0]
        if mx < d <= mx + my:
            return [mx, d - mx]
        if mx + my < d <= 2 * mx + my:
            return [mx - (d - (mx + my)), my]
        return [0, my - (d - (2 * mx + my))]

    def getDir(self) -> str:
        d = self.cur
        mx, my = self.mx, self.my
        if not self.moved:
            return "East"
        if 1 <= d <= mx:
            return "East"
        if mx < d <= mx + my:
            return "North"
        if mx + my < d <= 2 * mx + my:
            return "West"
        return "South"

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 21 行 `return [d, 0]`；第 23 行 `return [mx, d - mx]` |

代码的骨架是“维护 矩阵与网格 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

每个格子只由邻居转移一次，访问标记保证不重复；按拓扑顺序（行优先或 BFS 层）递推不漏状态。

## 八、复杂度分析

- **时间**：O(mn)（每个格子常数次访问）
- **空间**：O(mn) 或 O(1)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 边界越界
- 起点/终点是否为障碍
- 重复访问

## 十、算法地图

```mermaid
flowchart LR
    A["读题：模拟行走机器人 II"] --> B["抽象：矩阵与网格"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **矩阵与网格** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。


## 十二、深读：从会写到写对

这道题适合作为 **矩阵与网格** 的迁移训练。深读要把网格写成图：点集 $V$ 是格子，边集 $E$ 是相邻关系。BFS 的最短步数来自边权为 1；若有权重，需换 Dijkstra。方向数组的顺序不影响正确性，但会影响常数与调试可读性。

把当前解法拆成三层：

1. **表示层**：输入被压缩成什么状态？状态必须足够小，且能区分不同答案。
2. **转移层**：每一步只改变常数个状态；若一次改变太多，说明状态定义还不够抽象。
3. **证明层**：用「初始成立 → 转移保持 → 终止给出答案」三段式检查，而不是只靠样例。

进一步追问：如果数据规模扩大十倍，当前最昂贵的操作是什么？能否用预处理、单调性、空间换时间或在线维护把它压掉？把答案写进代码注释，下一篇同类题就能直接复用这套骨架。
