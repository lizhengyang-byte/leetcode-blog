---
title: "2513. 最小化两个数组中的最大值"
problem_id: "2513"
slug: "minimize-the-maximum-of-two-arrays"
difficulty: "中等"
category: "二分查找"
tags: ["数学", "二分查找", "数论", "容斥原理", "最小公倍数"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimize-the-maximum-of-two-arrays/"
generated: "2026-12-05"
---

# 2513. 最小化两个数组中的最大值

> **难度**：中等　**主题**：数学 · 二分查找 · 数论 · 容斥原理 · 最小公倍数　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimize-the-maximum-of-two-arrays/)

## 一、题意与约束

给你两个数组 `arr1` 和 `arr2` ，它们一开始都是空的。你需要往它们中添加正整数，使它们满足以下条件：

- `arr1` 包含 `uniqueCnt1` 个<strong>互不相同</strong> 的正整数，每个整数都 <strong>不能</strong>被 `divisor1` <strong>整除</strong> 。

- `arr2` 包含 `uniqueCnt2` 个<strong>互不相同</strong> 的正整数，每个整数都 <strong>不能</strong> 被 `divisor2` <strong>整除</strong> 。

- `arr1` 和 `arr2` 中的元素 <strong>互不相同</strong> 。

给你 `divisor1` ，`divisor2` ，`uniqueCnt1` 和 `uniqueCnt2` ，请你返回两个数组中 <strong>最大元素</strong> 的 <strong>最小值</strong> 。

<strong>示例 1：</strong>

```
输入：divisor1 = 2, divisor2 = 7, uniqueCnt1 = 1, uniqueCnt2 = 3
输出：4
解释：
我们可以把前 4 个自然数划分到 arr1 和 arr2 中。
arr1 = [1] 和 arr2 = [2,3,4] 。
可以看出两个数组都满足条件。
最大值是 4 ，所以返回 4 。
```

<strong>示例 2：</strong>

```
输入：divisor1 = 3, divisor2 = 5, uniqueCnt1 = 2, uniqueCnt2 = 1
输出：3
解释：
arr1 = [1,2] 和 arr2 = [3] 满足所有条件。
最大值是 3 ，所以返回 3 。
```

<strong>示例 3：</strong>

```
输入：divisor1 = 2, divisor2 = 4, uniqueCnt1 = 8, uniqueCnt2 = 2
输出：15
解释：
最终数组为 arr1 = [1,3,5,7,9,11,13,15] 和 arr2 = [2,6] 。
上述方案是满足所有条件的最优解。
```

<strong>提示：</strong>

- `2 <= divisor1, divisor2 <= 10⁵`

- `1 <= uniqueCnt1, uniqueCnt2 < 10⁹`

- `2 <= uniqueCnt1 + uniqueCnt2 <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**最小化两个数组中的最大值**。它被标记为「数学、二分查找、数论、容斥原理」，难度为「中等」。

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
from math import lcm

class Solution:
    def minimizeSet(self, divisor1: int, divisor2: int, uniqueCnt1: int, uniqueCnt2: int) -> int:
        L = lcm(divisor1, divisor2)
        def ok(x):
            bad1 = x // divisor1
            bad2 = x // divisor2
            both = x // L
            f1 = x - bad1
            f2 = x - bad2
            fb = x - bad1 - bad2 + both
            return uniqueCnt1 <= f1 and uniqueCnt2 <= f2 and uniqueCnt1 + uniqueCnt2 <= f1 + f2 - fb
        lo = 1
        hi = 10**10
        while lo < hi:
            mid = (lo + hi) // 2
            if ok(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 16 行：`while lo < hi:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 13 行 `return uniqueCnt1 <= f1 and uniqueCnt2 <= f2 and uniqueCnt1 + un`；第 22 行 `return lo` |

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
    A["读题：最小化两个数组中的最大值"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

