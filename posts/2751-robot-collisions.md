---
title: "2751. 机器人碰撞"
problem_id: "2751"
slug: "robot-collisions"
difficulty: "困难"
category: "堆与有序集合"
tags: ["栈", "数组", "排序", "模拟"]
language: "Python 3"
source: "https://leetcode.cn/problems/robot-collisions/"
generated: "2026-12-05"
---

# 2751. 机器人碰撞

> **难度**：困难　**主题**：栈 · 数组 · 排序 · 模拟　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/robot-collisions/)

## 一、题意与约束

现有 `n` 个机器人，编号从 <strong>1</strong> 开始，每个机器人包含在路线上的位置、健康度和移动方向。

给你下标从 <strong>0</strong> 开始的两个整数数组 `positions`、`healths` 和一个字符串 `directions`（`directions[i]` 为 <strong>'L'</strong> 表示 <strong>向左</strong> 或 <strong>'R'</strong> 表示 <strong>向右</strong>）。 `positions` 中的所有整数 <strong>互不相同</strong> 。

所有机器人以 <strong>相同速度</strong> <strong>同时</strong> 沿给定方向在路线上移动。如果两个机器人移动到相同位置，则会发生 <strong>碰撞</strong> 。

如果两个机器人发生碰撞，则将 <strong>健康度较低</strong> 的机器人从路线中 <strong>移除</strong> ，并且另一个机器人的健康度 <strong>减少 1</strong> 。幸存下来的机器人将会继续沿着与之前 <strong>相同</strong> 的方向前进。如果两个机器人的健康度相同，则将二者都从路线中移除。

请你确定全部碰撞后幸存下的所有机器人的 <strong>健康度</strong> ，并按照原来机器人编号的顺序排列。即机器人 1 （如果幸存）的最终健康度，机器人 2 （如果幸存）的最终健康度等。 如果不存在幸存的机器人，则返回空数组。

在不再发生任何碰撞后，请你以数组形式，返回所有剩余机器人的健康度（按机器人输入中的编号顺序）。

<strong>注意：</strong>位置 `positions` 可能是乱序的。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/05/15/image-20230516011718-12.png)

```
输入：positions = [5,4,3,2,1], healths = [2,17,9,15,10], directions = "RRRRR"
输出：[2,17,9,15,10]
解释：在本例中不存在碰撞，因为所有机器人向同一方向移动。所以，从第一个机器人开始依序返回健康度，[2, 17, 9, 15, 10] 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/05/15/image-20230516004433-7.png)

```
输入：positions = [3,5,2,6], healths = [10,10,15,12], directions = "RLRL"
输出：[14]
解释：本例中发生 2 次碰撞。首先，机器人 1 和机器人 2 将会碰撞，因为二者健康度相同，二者都将被从路线中移除。接下来，机器人 3 和机器人 4 将会发生碰撞，由于机器人 4 的健康度更小，则它会被移除，而机器人 3 的健康度变为 15 - 1 = 14 。仅剩机器人 3 ，所以返回 [14] 。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/05/15/image-20230516005114-9.png)

```
输入：positions = [1,2,5,6], healths = [10,10,11,11], directions = "RLRL"
输出：[]
解释：机器人 1 和机器人 2 将会碰撞，因为二者健康度相同，二者都将被从路线中移除。机器人 3 和机器人 4 将会碰撞，因为二者健康度相同，二者都将被从路线中移除。所以返回空数组 [] 。
```

<strong>提示：</strong>

- `1 <= positions.length == healths.length == directions.length == n <= 10⁵`

- `1 <= positions[i], healths[i] <= 10⁹`

- `directions[i] == 'L'` 或 `directions[i] == 'R'`

- `positions` 中的所有值互不相同

## 二、思考过程

先抓住题目的对象与目标：**机器人碰撞**。它被标记为「栈、数组、排序、模拟」，难度为「困难」。

第一层思考：每次只需要当前最小/最大候选，而不需要完整排序。堆用局部有序性换取更低的维护成本；有序集合则支持排名与前后驱查询。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **堆与有序集合**。形式化建模如下：

堆维护偏序：父节点不大于（或不小于）子节点。插入与删除堆顶的代价为 $O(\log n)$，取极值为 $O(1)$。若只需前 $k$ 个候选，保留大小为 $k$ 的堆即可把空间压到 $O(k)$。

![堆与有序集合结构示意图](../assets/diagrams/heap.svg)

*图：局部堆序：堆顶始终是当前最优候选。*

## 四、算法设计

1. 选择极值方向
2. 维护容量或堆序
3. 弹出无效候选
4. 取堆顶作为答案

## 五、代码实现

```python3

class Solution:
    def survivedRobotsHealths(self, positions: List[int], healths: List[int], directions: str) -> List[int]:
        n = len(positions)
        order = sorted(range(n), key=lambda i: positions[i])
        stack = []
        alive = [True] * n
        for i in order:
            if directions[i] == 'R':
                stack.append(i)
                continue
            h = healths[i]
            while h > 0 and stack:
                j = stack[-1]
                hj = healths[j]
                if hj < h:
                    alive[j] = False
                    stack.pop()
                    h -= 1
                elif hj == h:
                    alive[j] = False
                    stack.pop()
                    h = 0
                    alive[i] = False
                else:
                    healths[j] = hj - 1
                    h = 0
                    alive[i] = False
            if h > 0:
                healths[i] = h
            else:
                alive[i] = False
        res = []
        for i in range(n):
            if alive[i]:
                res.append(healths[i])
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 8 行：`for i in order:` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 栈保存待处理状态 |
| 返回 | 第 37 行 `return res` |

代码的骨架是“维护 堆与有序集合 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

堆序保证堆顶是当前极值；每次弹出后下沉恢复堆序，因此连续取出的序列单调。

## 八、复杂度分析

- **时间**：O(n log n)（堆操作）或 O(n log k)
- **空间**：O(n) 或 O(k)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 堆顶为空
- 相同优先级元素的稳定性
- 容量 k 大于元素数

## 十、算法地图

```mermaid
flowchart LR
    A["读题：机器人碰撞"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

