---
title: "3771. 探索地牢的得分"
problem_id: "3771"
slug: "total-score-of-dungeon-runs"
difficulty: "中等"
category: "二分查找"
tags: ["数组", "二分查找", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/total-score-of-dungeon-runs/"
generated: "2026-12-05"
---

# 3771. 探索地牢的得分

> **难度**：中等　**主题**：数组 · 二分查找 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/total-score-of-dungeon-runs/)

## 一、题意与约束

给你一个 <strong>正整数</strong> `hp` 和两个 <strong>正整数</strong>数组 `damage` 和 `requirement`，数组下标从 <strong>1</strong> 开始。

有一个地牢，里面有 `n` 个陷阱房间，编号从 1 到 `n`。进入编号为 `i` 的房间会使你的生命值减少 `damage[i]`。减少后，如果你的剩余生命值<strong>至少</strong>为 `requirement[i]`，你可以从该房间获得 <strong>1 分</strong>。

定义 `score(j)` 为从房间 `j` 开始，依次进入房间 `j`, `j + 1`, ..., `n` 时可以获得的<strong>总分</strong>。

返回整数 `score(1) + score(2) + ... + score(n)`，即从所有起始房间计算的分数总和。

<strong>注意：</strong> 你不能跳过房间。即使你的生命值降为非正数，你仍然可以继续进入房间。

<strong>示例 1：</strong>

<strong>输入：</strong> hp = 11, damage = [3,6,7], requirement = [4,2,5]

<strong>输出：</strong> 3

<strong>解释：</strong>

`score(1) = 2`, `score(2) = 1`, `score(3) = 0`。总分为 `2 + 1 + 0 = 3`。

例如，`score(1) = 2`，因为从房间 1 开始可以获得 2 分：

- 你从 11 点生命值开始。

- 进入房间 1，生命值变为 `11 - 3 = 8`。因为 `8 >= 4`，你获得 1 分。

- 进入房间 2，生命值变为 `8 - 6 = 2`。因为 `2 >= 2`，你获得 1 分。

- 进入房间 3，生命值变为 `2 - 7 = -5`。因为 `-5 < 5`，你没有获得分数。

<strong>示例 2：</strong>

<strong>输入：</strong> hp = 2, damage = [10000,1], requirement = [1,1]

<strong>输出：</strong> 1

<strong>解释：</strong>

`score(1) = 0`, `score(2) = 1`。总分为 `0 + 1 = 1`。

`score(1) = 0`，因为从房间 1 开始无法获得任何分数：

- 你从 2 点生命值开始。

- 进入房间 1，生命值变为 `2 - 10000 = -9998`。因为 `-9998 < 1`，你没有获得分数。

- 进入房间 2，生命值变为 `-9998 - 1 = -9999`。因为 `-9999 < 1`，你没有获得分数。

`score(2) = 1`，因为从房间 2 开始可以获得 1 分：

- 你从 2 点生命值开始。

- 进入房间 2，生命值变为 `2 - 1 = 1`。因为 `1 >= 1`，你获得 1 分。

<strong>提示：</strong>

- `1 <= hp <= 10⁹`

- `1 <= n == damage.length == requirement.length <= 10⁵`

- `1 <= damage[i], requirement[i] <= 10⁴`

## 二、思考过程

先抓住题目的对象与目标：**探索地牢的得分**。它被标记为「数组、二分查找、前缀和」，难度为「中等」。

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
import bisect

class Solution:
    def totalScore(self, hp: int, damage: List[int], requirement: List[int]) -> int:
        n = len(damage)
        D = [0] * (n + 1)
        for i in range(n):
            D[i + 1] = D[i] + damage[i]
        vals = sorted(set(D))
        idx = {v: i + 1 for i, v in enumerate(vals)}
        m = len(vals)
        bit = [0] * (m + 2)

        def add(i):
            while i <= m:
                bit[i] += 1
                i += i & -i

        def pref(i):
            s = 0
            while i > 0:
                s += bit[i]
                i -= i & -i
            return s

        ans = 0
        for i in range(n):
            add(idx[D[i]])
            thr = D[i + 1] + requirement[i] - hp
            pos = bisect.bisect_left(vals, thr)
            if pos < m:
                ans += pref(m) - pref(pos)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 8 行：`for i in range(n):` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 25 行 `return s`；第 34 行 `return ans` |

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
    A["读题：探索地牢的得分"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

