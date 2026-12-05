---
title: "4008. 击败所有怪物的最小初始强度"
problem_id: "4008"
slug: "minimum-initial-strength-to-defeat-all-monsters"
difficulty: "中等"
category: "二分查找"
tags: ["贪心", "数组", "二分查找", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-initial-strength-to-defeat-all-monsters/"
generated: "2026-12-05"
---

# 4008. 击败所有怪物的最小初始强度

> **难度**：中等　**主题**：贪心 · 数组 · 二分查找 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-initial-strength-to-defeat-all-monsters/)

## 一、题意与约束

给你一个整数数组 `monsters`，其中 `monsters[i]` 表示第 `i` 个怪物的强度。

同时给你一个二维整数数组 `boosts`，其中 `boosts[i] = [l<sub>i</sub>, r<sub>i</sub>, v<sub>i</sub>]` 表示与下标在 `[l<sub>i</sub>, r<sub>i</sub>]` 范围内的任意怪物战斗时，你的 <strong>临时加成</strong> 会增加 `v<sub>i</sub>`。加成范围可能会重叠，所有适用的加成值将被相加。

你以一个 <strong>非负</strong> 初始强度开始，并从左到右依次与怪物战斗。

对于下标为 `i` 的每个怪物：

- 令 `bonus` 为适用于怪物 `i` 的所有加成值之 <strong>和</strong>。

- 只有你的当前强度加上 `bonus` <strong>至少</strong> 为 `monsters[i]` 时，你才能击败该怪物。

- 击败怪物后，你的当前强度会减少 `monsters[i]`。如果强度变为 <strong>负数</strong>，则将其设置为 0。

返回击败所有怪物所需的 <strong>最小</strong> 初始强度。

注意：临时加成仅用于确定是否可以击败当前怪物。它不会以其他方式改变你的当前强度。

<strong>示例 1：</strong>

<strong>输入：</strong> monsters = [5,10,15], boosts = [[1,1,10]]

<strong>输出：</strong> 30

<strong>解释：</strong>

让我们以 30 的初始强度开始。

- `monsters[0] = 5`：在下标 0 处，加成为 0。由于 `30 + 0 >= 5`，该怪物可以被击败。强度变为 `30 - 5 = 25`。

- `monsters[1] = 10`：在下标 1 处，加成为 10。由于 `25 + 10 >= 10`，该怪物可以被击败。强度变为 `25 - 10 = 15`。

- `monsters[2] = 15`：在下标 2 处，加成为 0。由于 `15 + 0 >= 15`，该怪物可以被击败。强度变为 `15 - 15 = 0`。

因此，所需的最小初始强度是 30。

<strong>示例 2：</strong>

<strong>输入：</strong> monsters = [5,10,15], boosts = [[1,2,10],[1,2,5]]

<strong>输出：</strong> 5

<strong>解释：</strong>

让我们以 5 的初始强度开始。

- `monsters[0] = 5`：加成为 0。由于 `5 + 0 >= 5`，该怪物可以被击败。强度变为 `5 - 5 = 0`。

- `monsters[1] = 10`：两个重叠的加成提供 `bonus = 10 + 5 = 15`。由于 `0 + 15 >= 10`，该怪物可以被击败。强度保持为 0。

- `monsters[2] = 15`：两个重叠的加成再次提供 `bonus = 15`。由于 `0 + 15 >= 15`，该怪物可以被击败。强度保持为 0。

因此，所需的最小初始强度是 5。

<strong>提示：</strong>

- `1 <= monsters.length <= 5 * 10⁴`

- `1 <= monsters[i] <= 10⁹`

- `0 <= boosts.length <= 5 * 10⁴`

- `boosts[i] == [l<sub>i</sub>, r<sub>i</sub>, v<sub>i</sub>]`

- `0 <= l<sub>i</sub><= r<sub>i</sub>< monsters.length`

- `1 <= v<sub>i</sub><= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**击败所有怪物的最小初始强度**。它被标记为「贪心、数组、二分查找、前缀和」，难度为「中等」。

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
class Solution:
    def minInitialStrength(self, monsters: list[int], boosts: list[list[int]]) -> int:
        n = len(monsters)
        diff = [0] * (n + 1)
        for l, r, v in boosts:
            diff[l] += v; diff[r + 1] -= v
        bonus = [0] * n; cur = 0
        for i in range(n):
            cur += diff[i]; bonus[i] = cur
        def ok(S):
            c = S
            for m, b in zip(monsters, bonus):
                if c + b < m: return False
                c = max(0, c - m)
            return True
        lo, hi = 0, sum(monsters)
        while lo < hi:
            mid = (lo + hi) // 2
            if ok(mid): hi = mid
            else: lo = mid + 1
        return lo

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 5 行：`for l, r, v in boosts:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 13 行 `if c + b < m: return False`；第 15 行 `return True` |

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
    A["读题：击败所有怪物的最小初始强度"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

