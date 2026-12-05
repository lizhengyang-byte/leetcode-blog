---
title: "3479. 水果成篮 III"
problem_id: "3479"
slug: "fruits-into-baskets-iii"
difficulty: "中等"
category: "二分查找"
tags: ["线段树", "数组", "二分查找", "有序集合"]
language: "Python 3"
source: "https://leetcode.cn/problems/fruits-into-baskets-iii/"
generated: "2026-12-05"
---

# 3479. 水果成篮 III

> **难度**：中等　**主题**：线段树 · 数组 · 二分查找 · 有序集合　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/fruits-into-baskets-iii/)

## 一、题意与约束

给你两个长度为 `n` 的整数数组，`fruits` 和 `baskets`，其中 `fruits[i]` 表示第 `i` 种水果的 <strong>数量</strong>，`baskets[j]` 表示第 `j` 个篮子的 <strong>容量</strong>。

你需要对 `fruits` 数组从左到右按照以下规则放置水果：

- 每种水果必须放入第一个 <strong>容量大于等于</strong> 该水果数量的 <strong>最左侧可用篮子</strong> 中。

- 每个篮子只能装 <strong>一种</strong> 水果。

- 如果一种水果 <strong>无法放入</strong> 任何篮子，它将保持 <strong>未放置</strong>。

返回所有可能分配完成后，剩余未放置的水果种类的数量。

<strong>示例 1</strong>

<strong>输入：</strong> fruits = [4,2,5], baskets = [3,5,4]

<strong>输出：</strong> 1

<strong>解释：</strong>

- `fruits[0] = 4` 放入 `baskets[1] = 5`。

- `fruits[1] = 2` 放入 `baskets[0] = 3`。

- `fruits[2] = 5` 无法放入 `baskets[2] = 4`。

由于有一种水果未放置，我们返回 1。

<strong>示例 2</strong>

<strong>输入：</strong> fruits = [3,6,1], baskets = [6,4,7]

<strong>输出：</strong> 0

<strong>解释：</strong>

- `fruits[0] = 3` 放入 `baskets[0] = 6`。

- `fruits[1] = 6` 无法放入 `baskets[1] = 4`（容量不足），但可以放入下一个可用的篮子 `baskets[2] = 7`。

- `fruits[2] = 1` 放入 `baskets[1] = 4`。

由于所有水果都已成功放置，我们返回 0。

<strong>提示：</strong>

- `n == fruits.length == baskets.length`

- `1 <= n <= 10⁵`

- `1 <= fruits[i], baskets[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**水果成篮 III**。它被标记为「线段树、数组、二分查找、有序集合」，难度为「中等」。

第一层思考：答案空间具有单调性：若某个候选可行，则比它更保守的候选也可行（或反之）。于是不必逐项枚举，只需维护一个始终包含答案的区间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **二分查找**。形式化建模如下：

设候选域为有序集合 $A$，谓词 $P:A\to\lbrace 0,1\rbrace$ 单调：$P(x)=1\Rightarrow P(y)=1\ (y\ge x)$。二分维护区间 $[L,R]$，并保持“答案始终在区间内”的不变量：
$$L\le x^{*}<R,\qquad mid=\left\lfloor\frac{L+R}{2}\right\rfloor.$$
每轮排除一半，区间长度满足 $R-L\le 2^{-t}(R_0-L_0)$，故至多 $O(\log n)$ 轮。

![二分查找结构示意图](../assets/diagrams/binary.svg)

*图：区间折半：每轮排除一半候选。*

## 四、算法设计

1. 确定单调谓词
2. 设定闭/半开区间
3. 循环折半并保持不变量
4. 返回边界答案

## 五、代码实现

```python3
from typing import List

class Solution:
    def numOfUnplacedFruits(self, fruits: List[int], baskets: List[int]) -> int:
        n = len(baskets)
        size = 1
        while size < n:
            size *= 2
        tree = [0] * (2 * size)
        for i, b in enumerate(baskets):
            tree[size + i] = b
        for i in range(size - 1, 0, -1):
            tree[i] = max(tree[2 * i], tree[2 * i + 1])

        def first(node, l, r, x):
            if tree[node] < x:
                return -1
            if l == r:
                return l
            mid = (l + r) // 2
            res = first(2 * node, l, mid, x)
            if res != -1:
                return res
            return first(2 * node + 1, mid + 1, r, x)

        def put(idx):
            p = size + idx
            tree[p] = 0
            p //= 2
            while p:
                tree[p] = max(tree[2 * p], tree[2 * p + 1])
                p //= 2

        ans = 0
        for f in fruits:
            idx = first(1, 0, size - 1, f)
            if idx == -1 or idx >= n:
                ans += 1
            else:
                put(idx)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 7 行：`while size < n:` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 17 行 `return -1`；第 19 行 `return l` |

代码的骨架是“维护 二分查找 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

不变量：答案始终位于当前区间。折半时被排除的一半不可能含答案，归纳得区间收敛到唯一答案。

## 八、复杂度分析

- **时间**：O(log n) 量级（每次把候选区间折半）
- **空间**：O(1) 或 O(log n)（取决于是否保留辅助数组）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 区间取闭还是半开
- `mid` 是否可能死循环
- 谓词等号边界

## 十、算法地图

```mermaid
flowchart LR
    A["读题：水果成篮 III"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

