---
title: "4045. 统计机器人组数"
problem_id: "4045"
slug: "count-robot-groups"
difficulty: "中等"
category: "堆与有序集合"
tags: ["栈", "数组", "单调栈"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-robot-groups/"
generated: "2026-12-05"
---

# 4045. 统计机器人组数

> **难度**：中等　**主题**：栈 · 数组 · 单调栈　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-robot-groups/)

## 一、题意与约束

给你一个 <strong>严格递增</strong>的整数数组 `position`，其中 `position[i]` 是第 `i` 个机器人（下标从 0 开始）在时间 `t = 0` 时的初始位置。

另给你一个整数数组 `speed`，其中 `speed[i]` 是第 `i` 个机器人的恒定速度（单位：单位/秒），以及一个整数 `distance`。

时间是连续的，以秒为单位。速度为 `v` 的机器人或机器人组在任意 `t` 秒的时间间隔内向右移动 `v * t` 个单位。

每当两个机器人或组之间的距离至多为 `distance` 时，它们就会合并成一个机器人组。

如果多个机器人或机器人组在同一时间满足合并条件，则所有合并 <strong>同时</strong>发生。具体而言，任何相邻位置相差至多为 `distance` 的相连机器人或组都会合并为一个机器人组。

合并后，生成的机器人组将继承该组中 <strong>最右侧机器人</strong>的当前位置和速度。一旦合并，机器人将永不分离。

返回在所有可能的合并发生后剩余的组数。

如果数组中的每个元素都严格大于其前一个元素（如果存在），则该数组是 <strong>严格递增</strong>的。

<strong>示例 1：</strong>

<strong>输入：</strong> position = [1,5,6,20], speed = [4,3,2,3], distance = 1

<strong>输出：</strong> 2

<strong>解释：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2026/08/09/c4drawio.png)

</strong>

- 最初，组为 {R<sub>1</sub>}、{R<sub>2</sub>}、{R<sub>3</sub>} 和 {R<sub>4</sub>}。

- 在 `t = 0` 时，分别位于位置 5 和 6 的机器人 R<sub>2</sub> 和 R<sub>3</sub> 合并，因为它们相距 1 个单位。生成的组以最右侧机器人 R<sub>3</sub> 的位置和速度移动。现在的组为 {R<sub>1</sub>}、{R<sub>2</sub>, R<sub>3</sub>} 和 {R<sub>​4</sub>}。

- 随后在 `t = 2` 时，机器人 R<sub>1</sub> 追上组 {R<sub>2</sub>, R<sub>3</sub>} 并与其合并。现在的组为 {R<sub>1</sub>, R<sub>2</sub>, R<sub>3</sub>} 和 {R<sub>​4</sub>}。

因此，答案是 2。

<strong>示例 2：</strong>

<strong>输入：</strong> position = [1,5,9], speed = [3,2,2], distance = 2

<strong>输出：</strong> 2

<strong>解释：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2026/08/09/c5.png)

</strong>

- 最初，组为 {R<sub>1</sub>}、{R<sub>2</sub>} 和 {R<sub>3</sub>}。

- 在 `t = 2` 时，机器人 R<sub>1</sub> 追上机器人 R<sub>2</sub> 并与其合并。生成的组以最右侧机器人 R<sub>2</sub> 的位置和速度移动。现在的组为 {R<sub>1</sub>, R<sub>2</sub>} 和 {R<sub>3</sub>}。

因此，答案是 2。

<strong>示例 3：</strong>

<strong>输入：</strong> position = [9], speed = [8], distance = 5

<strong>输出：</strong> 1

<strong>解释：</strong>

最初只有一个组。因此，答案是 1。

<strong>提示：</strong>

- `1 <= position.length == speed.length <= 10⁵`

- `1 <= position[i], speed[i], distance <= 10⁹`

- `position` 严格递增。

## 二、思考过程

先抓住题目的对象与目标：**统计机器人组数**。它被标记为「栈、数组、单调栈」，难度为「中等」。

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
    def countGroups(self, position: List[int], speed: List[int], distance: int) -> int:
        stack = []  # (leftmost position, rightmost position, speed of rightmost robot)
        for i in range(len(position) - 1, -1, -1):
            left = position[i]
            right = position[i]
            v = speed[i]
            while stack:
                L, Rp, V = stack[-1]
                if L - right <= distance or v > V:
                    right = Rp
                    v = V
                    stack.pop()
                else:
                    break
            stack.append((left, right, v))
        return len(stack)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 5 行：`for i in range(len(position) - 1, -1, -1):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 栈保存待处理状态 |
| 返回 | 第 18 行 `return len(stack)` |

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
    A["读题：统计机器人组数"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

