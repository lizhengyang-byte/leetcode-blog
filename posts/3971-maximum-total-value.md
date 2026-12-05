---
title: "3971. 最大总价值"
problem_id: "3971"
slug: "maximum-total-value"
difficulty: "困难"
category: "二分查找"
tags: ["贪心", "数组", "数学", "二分查找"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-total-value/"
generated: "2026-12-05"
---

# 3971. 最大总价值

> **难度**：困难　**主题**：贪心 · 数组 · 数学 · 二分查找　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-total-value/)

## 一、题意与约束

给你两个整数数组 `value` 和 `decay`，以及一个整数 `m`。

- `value[i]` 表示下标 `i` 的初始价值。

- `decay[i]` 表示每次选择下标 `i` 后，该下标的价值会减少的数值。

你可以多次 <strong>选择</strong>任意下标。所有下标的总选择次数不得超过 `m`。

如果重复选择下标 `i`，第 `t` 次（从 1 开始计数）获得的价值为 `value[i] - decay[i] * (t - 1)`。

返回你能够获得的 <strong>最大</strong> 总价值。由于答案可能很大，请返回其对 `10⁹+ 7` 取模后的结果。

<strong>示例 1：</strong>

<strong>输入：</strong> value = [6,5,4], decay = [2,1,1], m = 4

<strong>输出：</strong> 19

<strong>解释：</strong>

一种最优选择序列如下：

- 选择下标 0，获得的价值为 6。

- 选择下标 1，获得的价值为 5。

- 选择下标 2，获得的价值为 4。

- 再次选择下标 0，获得的价值为 `6 - 2 = 4`。

总价值为 `6 + 5 + 4 + 4 = 19`。在至多 4 次选择中，没有其他选择序列能获得更高的总价值。

<strong>示例 2：</strong>

<strong>输入：</strong> value = [7,2,2], decay = [3,2,1], m = 2

<strong>输出：</strong> 11

<strong>解释：</strong>

一种最优选择序列如下：

- 选择下标 0，获得的价值为 7。

- 再次选择下标 0，获得的价值为 `7 - 3 = 4`。

总价值为 `7 + 4 = 11`。

<strong>示例 3：</strong>

<strong>输入：</strong> value = [4,3], decay = [5,4], m = 5

<strong>输出：</strong> 7

<strong>解释：</strong>

一种最优选择序列如下：

- 选择下标 0，获得的价值为 4。

- 选择下标 1，获得的价值为 3。

总价值为 `4 + 3 = 7`。

<strong>提示：</strong>

- `1 <= value.length == decay.length <= 10⁵`

- `1 <= value[i], decay[i] <= 10⁹`

- `1 <= m <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**最大总价值**。它被标记为「贪心、数组、数学、二分查找」，难度为「困难」。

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
    def maxTotalValue(self, value: List[int], decay: List[int], m: int) -> int:
        MOD = 10**9 + 7
        n = len(value)
        v = value
        d = decay

        def agg(T):
            cnt = 0
            sm = 0
            for i in range(n):
                vi = v[i]
                if vi >= T:
                    k = (vi - T) // d[i] + 1
                    cnt += k
                    sm += k * vi - d[i] * (k * (k - 1) // 2)
            return cnt, sm

        hi = max(v)
        low = 0
        # largest T with cnt(T) >= m
        lo_v = 0
        hi_v = hi
        while lo_v < hi_v:
            mid = (lo_v + hi_v + 1) // 2
            if agg(mid)[0] >= m:
                lo_v = mid
            else:
                hi_v = mid - 1
        T = lo_v
        if T <= 0:
            total = agg(1)[1]
        else:
            c2, s2 = agg(T + 1)
            total = s2 + (m - c2) * T
        return total % MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 12 行：`for i in range(n):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 18 行 `return cnt, sm`；第 37 行 `return total % MOD` |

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
    A["读题：最大总价值"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

